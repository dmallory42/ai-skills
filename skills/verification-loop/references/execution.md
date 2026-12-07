# Retained verification evidence

Use the standard-library runner at [scripts/verify.py](../scripts/verify.py) for multi-step command verification. It supports POSIX systems with Python 3 and Git. It records one check per invocation; it does not select suites, repair environments, retry failures or spawn agents.

## Run a check

From the repository, select relevant source, configuration and dependency inputs. Scopes are repository-relative Git pathspecs; an explicit ignored file can also be an input.

```sh
python3 /path/to/verification-loop/scripts/verify.py run \
  --ledger .scratch/task/verification.json \
  --name targeted-js \
  --scope path/to/package \
  --scope pnpm-lock.yaml \
  --expect '[1-9][0-9]* passed' \
  -- pnpm --filter=package-name test:js --maxWorkers=4
```

This is an invocation example, not a universal command or worker recommendation. Use the measured environment and actual repository scripts. An output marker is optional, but useful where exit zero can mean zero tests/files checked. Silent tools such as `git diff --check` need no marker.

Each check retains its argv, input fingerprints, selected locale/PATH values, executable identity, start time, wall duration, exit code and a complete stdout/stderr log. Do not put credentials in argv or context strings. Keep ledgers local and out of Git.

A failing command returns nonzero. Exit zero with a missing required marker or output artifact is unverified. Inputs changed during execution make the result stale. Interruption/timeout is not a pass. Dependent invocations must use `&&` or equivalent explicit status handling.

## Reuse deliberately

Checks run by default. Add `--reuse` only after establishing that the check is deterministic for the selected inputs and context. Matching successful evidence with a retained log can then be reused without executing the command.

- Include relevant installed dependency manifests when lockfile and installation may differ.
- Use `--context key=value` for measured external inputs such as a container identity or runtime version. The runner cannot discover every application dependency or state change.
- For builds, select generated files with repeated `--artifact PATH`. Missing or changed outputs invalidate reuse. Do not claim build freshness if relevant outputs are not represented.
- Do not automatically reuse browser, database, network or cleanup checks based on source hashes. Their external state can change independently. Run cleanup and other mutations without `--reuse`.
- A Git-index-dependent command needs the index identity as context. For example, compute `git write-tree` again for `git diff --cached --check`; one source file's hash does not represent the whole index.

Scoping remains the agent's responsibility. The runner is an evidence recorder, not a proof that every relevant input was selected.

Existing evidence from the conversation can be retained without running a command. Record its source and verification limits separately from runner-executed checks. Do not fabricate original fingerprints, timestamps or attestations by binding an old result to today's inputs. The JSON ledger preserves additional fields such as `retained_evidence` and `blockers`.

## Observe and stop

For long checks, launch the invocation using the host's background execution facility and retain its supervisor output. Inspect within 60 seconds:

```sh
python3 /path/to/verification-loop/scripts/verify.py status \
  --ledger .scratch/task/verification.json
```

Status includes elapsed time, log size and log path. Read the log for actual progress. A running entry is not a pass; if its recorded supervisor PID has exited without a final result, treat it as interrupted and investigate before restarting. An optional `--timeout SECONDS` is an explicit budget, not a measured tool limit. No default timeout kills progressing required work.

Before tuning tools, distinguish model-response time from tool time using available session timing. Model-response time includes reasoning, generation and service latency; it is not a measurement of pure reasoning. Avoid adding a model decision between every routine command when an agreed batch can finish without one.

## Runner checks

```sh
python3 /path/to/verification-loop/scripts/test_verify.py -v
```

These test evidence boundaries, not application behaviour or whether an agent selected sufficient coverage.
