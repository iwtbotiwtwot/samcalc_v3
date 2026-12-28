"""Offline acceptance checks for both portable editions. No live accounts."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

DIST = Path(__file__).resolve().parents[2] / "dist"


class Editions(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.work = Path(tmp.name)

    def run_duck(self, *args, edition="Research", ok=True):
        package = DIST / f"Duck-{edition}-0.5.0.pyz"
        p = subprocess.run([sys.executable, str(package), *args], cwd=self.work,
                           env=dict(HOME=str(self.work), PATH=os.environ["PATH"], DUCK_CODEX="/missing"),
                           text=True, capture_output=True, timeout=55, stdin=subprocess.DEVNULL)
        self.assertEqual(p.returncode == 0, ok, p.stdout + p.stderr)
        return p.stdout + p.stderr

    def test_demo_and_integrity(self):
        self.run_duck("demo")
        job, = (self.work / "Duck").iterdir()
        self.assertEqual(len(json.loads((job / "results.json").read_text())["entries"]), 2)
        self.assertIn("Replayed 2", self.run_duck("replay", job))
        self.assertIn("Compare opposite directions", next(job.glob("*/transcripts/ONE/*window*.prompt.md")).read_text())
        (job / "target.md").write_text("changed")
        self.assertIn("target.md", self.run_duck("verify", job, ok=False))
        self.run_duck("replay", job, ok=False)

    def test_native_plan(self):
        (self.work / "profile").write_text("ONE here 0-1 1\n")
        out = self.run_duck("start", "Test", "--role", "ONE=Check", "--engine-memory", "8",
                            "--resources", "profile", "--peers", "1", "--plan", edition="Native")
        self.assertIn('"memory": 8', out)
        self.assertIn('"ONE": "Check"', out)
        self.assertFalse((self.work / "Duck").exists())
        self.run_duck("start", "Test", "--role", "THREE=Check", "--plan", ok=False)

    def test_engine_checks(self):
        self.run_duck("menu", edition="Native", ok=False)
        engine = self.work / "sam"
        engine.write_text('#!/bin/sh\necho \'{"status":"FAIL"}\'\n')
        engine.chmod(0o700)
        self.assertIn("verification failed", self.run_duck("menu", "--engine", ".", edition="Native", ok=False))
        engine.write_text('''#!/bin/sh
if [ "$1" = verify ]; then
echo '{"status":"PASS","identity":{"revision":"fixture"}}'
else
echo '{"native_menu":{"operations":{"ALPHA":"energy","BETA":"other"}}}'
fi
''')
        out = self.run_duck("menu", "energy", "--engine", ".", edition="Native")
        self.assertIn("ALPHA", out)
        self.assertNotIn("BETA", out)


if __name__ == "__main__":
    unittest.main()
