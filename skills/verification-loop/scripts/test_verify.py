"""Check the runner's evidence boundaries in disposable Git repositories."""
import json
import signal
import time
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

RUNNER = Path(__file__).with_name("verify.py")


class RunnerTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        (self.root / "source.txt").write_text("original")
        subprocess.run(["git", "add", "source.txt"], cwd=self.root, check=True)
        self.ledger = self.root / "evidence.json"
        self.command = [sys.executable, "-c",
                        "from pathlib import Path; p=Path('counter'); "
                        "p.write_text(str(int(p.read_text())+1) if p.exists() else '1'); "
                        "print('1 test passed')"]

    def argv(self, *options, command=None):
        return [sys.executable, str(RUNNER), "run", "--ledger", str(self.ledger),
                "--name", "unit", "--scope", "source.txt", *options,
                "--", *(command or self.command)]

    def execute(self, *options, command=None):
        return subprocess.run(self.argv(*options, command=command), cwd=self.root,
                              text=True, capture_output=True, timeout=10)

    def records(self):
        return json.loads(self.ledger.read_text())["checks"]

    def test_explicit_reuse_avoids_execution_and_default_does_not(self):
        self.assertEqual(self.execute().returncode, 0)
        reused = self.execute("--reuse")
        self.assertEqual(reused.returncode, 0)
        self.assertIn("REUSED", reused.stdout)
        self.assertEqual((self.root / "counter").read_text(), "1")
        self.assertEqual(self.execute().returncode, 0)
        self.assertEqual((self.root / "counter").read_text(), "2")

    def test_missing_log_invalidates_reuse(self):
        self.assertEqual(self.execute().returncode, 0)
        Path(self.records()[0]["log"]).unlink()
        self.assertEqual(self.execute("--reuse").returncode, 0)
        self.assertEqual((self.root / "counter").read_text(), "2")

    def test_changed_source_or_context_invalidates_reuse(self):
        self.assertEqual(self.execute("--context", "runtime=one").returncode, 0)
        (self.root / "source.txt").write_text("changed")
        self.assertEqual(self.execute("--reuse", "--context", "runtime=one").returncode, 0)
        self.assertEqual(self.execute("--reuse", "--context", "runtime=two").returncode, 0)
        self.assertEqual((self.root / "counter").read_text(), "3")

    def test_failed_commands_keep_exit_code_and_are_not_reused(self):
        command = [sys.executable, "-c", "print('failure evidence'); raise SystemExit(7)"]
        for _ in range(2):
            self.assertEqual(self.execute("--reuse", command=command).returncode, 7)
        self.assertEqual([row["status"] for row in self.records()], ["failed", "failed"])
        self.assertIn("failure evidence", Path(self.records()[0]["log"]).read_text())

    def test_exit_zero_without_expected_evidence_is_not_a_pass(self):
        result = self.execute("--expect", "[2-9] tests passed")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.records()[0]["status"], "unverified")
        self.assertEqual(self.records()[0]["exit_code"], 0)

    def test_changed_output_artifact_invalidates_build_reuse(self):
        command = [sys.executable, "-c", "from pathlib import Path; Path('output').write_text('built')"]
        self.assertEqual(self.execute("--artifact", "output", command=command).returncode, 0)
        (self.root / "output").write_text("overwritten")
        result = self.execute("--reuse", "--artifact", "output", command=command)
        self.assertEqual(result.returncode, 0)
        self.assertNotIn("REUSED", result.stdout)
        self.assertEqual(len(self.records()), 2)

    def test_input_mutation_during_execution_marks_evidence_stale(self):
        command = [sys.executable, "-c", "from pathlib import Path; Path('source.txt').write_text('raced')"]
        self.assertNotEqual(self.execute(command=command).returncode, 0)
        self.assertEqual(self.records()[0]["status"], "stale")

    def test_timeout_is_not_recorded_as_a_pass(self):
        command = [sys.executable, "-c", "import time; time.sleep(5)"]
        self.assertNotEqual(self.execute("--timeout", "0.1", command=command).returncode, 0)
        self.assertEqual(self.records()[0]["status"], "interrupted")

    def test_termination_stops_the_child_and_records_interruption(self):
        command = [sys.executable, "-c", "import time; print('ready', flush=True); time.sleep(5)"]
        process = subprocess.Popen(self.argv(command=command), cwd=self.root,
                                   stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
        self.addCleanup(lambda: process.poll() is None and process.kill())
        deadline = time.monotonic() + 3
        while time.monotonic() < deadline:
            if self.ledger.exists():
                log = Path(self.records()[0]["log"])
                if log.exists() and "ready" in log.read_text():
                    break
            time.sleep(.01)
        else:
            self.fail("Child did not start within the test budget")
        process.send_signal(signal.SIGTERM)
        self.assertEqual(process.communicate(timeout=3)[1], b"")
        self.assertNotEqual(process.returncode, 0)
        self.assertEqual(self.records()[0]["status"], "interrupted")

    def test_independent_concurrent_results_do_not_overwrite_each_other(self):
        command = [sys.executable, "-c", "import time; time.sleep(.1); print('passed')"]
        first = subprocess.Popen(self.argv(command=command), cwd=self.root,
                                 stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
        second = subprocess.Popen(self.argv(command=command), cwd=self.root,
                                  stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
        self.assertEqual(first.communicate(timeout=10)[1], b"")
        self.assertEqual(second.communicate(timeout=10)[1], b"")
        self.assertEqual(first.returncode, 0)
        self.assertEqual(second.returncode, 0)
        self.assertEqual(len(self.records()), 2)
        self.assertTrue(all(row["status"] == "passed" for row in self.records()))


if __name__ == "__main__":
    unittest.main()
