#!/usr/bin/env python3
"""Run one verification check with retained evidence and explicit, scoped reuse."""
import argparse
import contextlib
import datetime
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import sys
import time
import uuid


def digest(value):
    return hashlib.sha256(value).hexdigest()


def file_state(path):
    if not path.exists():
        return {"missing": True}
    if not path.is_file():
        raise ValueError(f"Expected a file, not a directory: {path}")
    return {"sha256": digest(path.read_bytes())}


def inputs(args):
    root = Path(subprocess.check_output(
        ["git", "rev-parse", "--show-toplevel"], text=True).strip())
    paths = subprocess.check_output(
        ["git", "-C", str(root), "ls-files", "-z", "--cached", "--others",
         "--exclude-standard", "--", *args.scope]).split(b"\0")
    names = {os.fsdecode(path) for path in paths if path}
    # Explicit ignored/runtime files are valid inputs too.
    for scope in args.scope:
        path = root / scope
        if path.is_file():
            names.add(scope)
    if not names:
        raise ValueError("No input files matched; select an explicit scope.")
    executable = shutil.which(args.command[0])
    executables = [executable] if executable else []
    if Path(args.command[0]).name in ("pnpm", "npm", "npx", "node"):
        executables.append(shutil.which("node"))
    runtime = {}
    for executable in executables:
        if executable:
            path = Path(executable).resolve()
            stat = path.stat()
            runtime[str(path)] = [stat.st_size, stat.st_mtime_ns]
    staged = subprocess.check_output(
        ["git", "-C", str(root), "diff", "--cached", "--binary", "--", *args.scope])
    return {"root": str(root), "cwd": str(Path.cwd()), "command": args.command,
            "runner_sha256": digest(Path(__file__).read_bytes()), "scopes": sorted(args.scope),
            "files": {name: file_state(root / name) for name in sorted(names)},
            "staged_sha256": digest(staged), "runtime": runtime,
            "context": sorted(args.context), "expect": args.expect,
            "environment": {key: os.environ.get(key) for key in
                            ("PATH", "LANG", "LC_ALL", "LC_CTYPE", "TZ")}}


@contextlib.contextmanager
def ledger_file(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with Path(str(path) + ".lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        data = json.loads(path.read_text()) if path.exists() else {"version": 1, "checks": []}
        yield data
        temporary = path.with_suffix(path.suffix + ".tmp")
        temporary.write_text(json.dumps(data, indent=2) + "\n")
        temporary.replace(path)


def artifacts(paths):
    return {str(Path(path).resolve()): file_state(Path(path)) for path in paths}


def run(args):
    args.command = args.command[1:] if args.command[:1] == ["--"] else args.command
    if not args.command:
        raise ValueError("Provide a command after --.")
    if args.expect:
        re.compile(args.expect)
    state = inputs(args)
    key = digest(json.dumps(state, sort_keys=True).encode())
    with ledger_file(args.ledger) as ledger:
        for prior in reversed(ledger["checks"]):
            if args.reuse and prior["name"] == args.name and prior.get("key") == key:
                if (prior["status"] == "passed" and Path(prior["log"]).is_file()
                        and prior.get("artifacts") == artifacts(args.artifact)):
                    print(f"REUSED {args.name}: {prior['id']} ({prior['log']})")
                    return 0
        identity = uuid.uuid4().hex[:12]
        log = args.ledger.parent / "logs" / f"{args.name}-{identity}.log"
        log.parent.mkdir(exist_ok=True)
        entry = {"id": identity, "name": args.name, "status": "running", "key": key,
                 "inputs": state, "log": str(log.resolve()), "pid": os.getpid(),
                 "started": datetime.datetime.now(datetime.timezone.utc).isoformat(),
                 "started_epoch": time.time()}
        ledger["checks"].append(entry)
    print(f"RUNNING {args.name}: log={log}", flush=True)
    started = time.monotonic()
    status, returncode, detail = "failed", None, ""
    try:
        with log.open("wb") as output:
            process = subprocess.Popen(args.command, stdout=output, stderr=subprocess.STDOUT,
                                       start_new_session=True)
            try:
                returncode = process.wait(timeout=args.timeout)
            except (subprocess.TimeoutExpired, KeyboardInterrupt):
                os.killpg(process.pid, signal.SIGTERM)
                try:
                    process.wait(timeout=3)
                except subprocess.TimeoutExpired:
                    os.killpg(process.pid, signal.SIGKILL)
                    process.wait()
                returncode = process.returncode
                status, detail = "interrupted", "Timeout or user interruption; not a pass."
        if not detail:
            status = "passed" if returncode == 0 else "failed"
            if returncode == 0 and args.expect and not re.search(args.expect, log.read_text(errors="replace")):
                status, detail = "unverified", "Exit zero, but the required evidence marker was absent."
            if inputs(args) != state:
                status, detail = "stale", "Inputs changed during the check; current state is not verified."
    except (OSError, ValueError) as error:
        status, detail = "failed", str(error)
    elapsed = round(time.monotonic() - started, 3)
    output_state = artifacts(args.artifact)
    if status == "passed" and any(value.get("missing") for value in output_state.values()):
        status, detail = "unverified", "An expected output artifact is missing."
    with ledger_file(args.ledger) as ledger:
        record = next(item for item in ledger["checks"] if item["id"] == identity)
        record.update(status=status, exit_code=returncode, elapsed_seconds=elapsed,
                      detail=detail, artifacts=output_state)
    print(f"{status.upper()} {args.name}: command_exit={returncode} elapsed={elapsed}s {detail}")
    if status != "passed" and log.exists():
        print("\n".join(log.read_text(errors="replace").splitlines()[-15:]))
    return 0 if status == "passed" else (returncode if returncode and 0 < returncode < 126 else 1)


def show(args):
    with ledger_file(args.ledger) as ledger:
        for entry in ledger["checks"]:
            log = Path(entry["log"])
            elapsed = entry.get("elapsed_seconds", round(time.time() - entry["started_epoch"], 1))
            print(f"{entry['name']}: {entry['status']} elapsed={elapsed}s "
                  f"log_bytes={log.stat().st_size if log.exists() else 0} log={log}")


def interrupt(_signal, _frame):
    raise KeyboardInterrupt()


def main():
    signal.signal(signal.SIGTERM, interrupt)
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    check = sub.add_parser("run")
    check.add_argument("--ledger", type=Path, required=True)
    check.add_argument("--name", required=True)
    check.add_argument("--scope", action="append", required=True,
                       help="Input file or Git pathspec, relative to repository root.")
    check.add_argument("--context", action="append", default=[],
                       help="Measured external state, e.g. container ID or runtime version.")
    check.add_argument("--artifact", action="append", default=[])
    check.add_argument("--expect", help="Regex required in output before recording a pass.")
    check.add_argument("--reuse", action="store_true", help="Explicitly allow reuse of matching evidence.")
    check.add_argument("--timeout", type=float, help="Optional execution budget in seconds.")
    check.add_argument("command", nargs=argparse.REMAINDER)
    status = sub.add_parser("status")
    status.add_argument("--ledger", type=Path, required=True)
    args = parser.parse_args()
    if args.action == "run" and not re.fullmatch(r"[a-zA-Z0-9_.-]+", args.name):
        parser.error("Use a simple check name containing letters, numbers, dots, underscores or hyphens.")
    try:
        return run(args) if args.action == "run" else show(args)
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        print(f"Verification runner error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
