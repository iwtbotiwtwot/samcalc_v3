"""Offline acceptance tests. Optionally set TEST_DUCK to the installed entry point."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
CMD = [os.environ["TEST_DUCK"]] if "TEST_DUCK" in os.environ else [sys.executable, str(ROOT / "Duck/essential.py")]


class Essential(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.cli = self.home / "stub"
        self.env = dict(HOME=tmp.name, PATH=os.environ["PATH"], DUCK_CODEX=str(self.cli),
                        PYTHONDONTWRITEBYTECODE="1")
        self.cli.write_text("""#!/bin/sh
if [ "$1" = login ] && [ "$2" = status ]; then exit 0; fi
exec python3 "$HOME/test-peer" "$@"
""")
        self.cli.chmod(0o700)
        (self.home / "test-peer").write_text("""import sys, json
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))
from samcalc_v3_0 import WorkRegister
prompt = sys.stdin.read()
assert WorkRegister.work_integer([0,0,0,1]) == 27
reply = "READY"
if "===== TARGET =====" in prompt and "The window is open" in prompt:
    assert "samcalc_v3_0" in prompt
    reply = "I calculated 27"
    Path("REPORT.md").write_text(reply)
Path(sys.argv[sys.argv.index("-o")+1]).write_text(reply)
print(json.dumps(dict(type="thread.started", thread_id="offline")))
print(json.dumps(dict(type="turn.started")))
print(json.dumps(dict(type="item.completed", item=dict(type="agent_message", text=reply, id="1"))))
print(json.dumps(dict(type="turn.completed", usage=dict(input_tokens=0, output_tokens=0))))
""")

    def cli_run(self, *args, answer="", success=True):
        p = subprocess.run(CMD + list(args), cwd=self.home, env=self.env, input=answer,
                           text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=50)
        self.assertEqual(p.returncode == 0, success, p.stdout)
        return p.stdout

    def test_setup(self):
        self.cli_run("setup", answer="my space\nsample\n")
        self.assertTrue((self.home / "my space").is_dir())
        self.assertIn("sample", self.cli_run("doctor"))
        self.assertIn("my space", self.cli_run("start", "Question", "--plan"))

    def test_no_account(self):
        self.cli.unlink()
        self.assertIn("Install the Codex CLI", self.cli_run("doctor"))
        self.assertIn("1.41421", self.cli_run("calc", "sqrt(2)", "--digits", "12"))
        self.assertIn("Preview only", self.cli_run("Test", "--plan"))
        self.cli_run("start", "Question", "--model", "sample", success=False)
        self.assertFalse((self.home / "Duck").exists())

    def test_plan_and_cancel(self):
        self.cli_run("start", "Test", "--peers", "0", "--plan", success=False)
        self.cli_run("start", "Test", "--read", "missing", "--plan", success=False)
        self.assertIn("Cancelled", self.cli_run("start", answer="Question\n2\n60\nsample\n\nno\n"))
        self.assertFalse((self.home / "Duck").exists())

    def test_start_with_scripted_peers(self):
        (self.home / "other.md").write_text("Do not share this.")
        (self.home / "reading.txt").write_text("other.md")
        output = self.cli_run("start", "Test", "--read", "reading.txt", "--model", "sample",
                              "--seconds", "10", answer="yes\n")
        reports = list(self.home.glob("Duck/*/DUCK_REPORT_*.md"))
        self.assertEqual(len(reports), 1, output)
        self.assertEqual(reports[0].read_text().count("I calculated 27"), 2, output)
        shared = list(self.home.glob("Duck/*/duck_run_*/reading/*"))
        self.assertTrue(any(f.name.endswith("reading.txt") for f in shared))
        self.assertFalse(any(f.name.endswith("other.md") for f in shared))


if __name__ == "__main__":
    unittest.main()
