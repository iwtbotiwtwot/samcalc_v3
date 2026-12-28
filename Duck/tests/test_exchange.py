"""Local Duck Research Exchange acceptance tests. No network or model calls."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]


class Exchange(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.study = self.root / "studies/DRX-000001"
        self.peer = self.root / "run/peers/ONE"
        self.peer.mkdir(parents=True)
        (self.peer / "REPORT.md").write_text("A small question")
        (self.peer / "RESULTS_INDEX.md").write_text("## ONE-1 | Fibonacci example\n")
        (self.peer / "private.py").write_text("raise RuntimeError")
        self.args = ["publish", "run", "--title", "Observation", "--field", "Math",
                     "--creator", "Example", "--license", "CC-BY-4.0",
                     "--id", self.study.name, "--out", str(self.study)]

    def cli(self, *args, edition="Essential", ok=True):
        cmd = [sys.executable, str(ROOT / "dist" / f"Duck-{edition}-0.4.0.pyz")]
        result = subprocess.run(cmd + list(args), cwd=self.root, text=True, capture_output=True)
        self.assertEqual(result.returncode == 0, ok, result.stderr)
        return result.stdout + result.stderr

    def seed(self):
        self.cli(*self.args)
        manifest = json.loads((self.study / "MANIFEST.json").read_text())
        (self.root / "INDEX.json").write_text(json.dumps({"format":1,"studies":[manifest]}))

    def test_round_trip(self):
        self.seed()
        self.assertFalse((self.study / "peers/ONE/private.py").exists())
        self.assertIn("ONE-1",self.cli("search","fibonacci","--catalog","."))
        self.cli("import",self.study.name,"--catalog",".",edition="Native")
        self.cli("continue",self.study.name,"--catalog",".",edition="Research")
        study = self.root / "DRX-000001-next"
        self.assertTrue((study / "prior/peers/ONE/REPORT.md").is_file())
        self.assertEqual(json.loads((study / "PARENT.json").read_text())["id"],self.study.name)
        self.cli("import", self.study.name, "--catalog", ".", ok=False)

    def test_alteration(self):
        self.seed()
        (self.study / "SUMMARY.md").write_text("changed")
        self.assertIn("Digest mismatch",self.cli("import", self.study.name, "--catalog",".",ok=False))
        self.assertFalse((self.root / self.study.name).exists())

    def test_reject_private_input(self):
        (self.peer / "REPORT.md").write_text("/home/researcher/private")
        self.assertIn("private",self.cli(*self.args,ok=False))
        self.assertFalse(self.study.exists())

    def test_reject_links(self):
        (self.peer / "REPORT.md").unlink()
        (self.peer / "REPORT.md").symlink_to(self.peer / "private.py")
        self.cli(*self.args,ok=False)
        self.assertFalse(self.study.exists())

    def test_invalid_path(self):
        self.seed()
        index = self.root / "INDEX.json"
        data = json.loads(index.read_text())
        data["studies"][0]["files"]["../escape"]="a"*64
        index.write_text(json.dumps(data))
        self.cli("import", self.study.name, "--catalog",".",ok=False)
        self.assertFalse((self.root / "escape").exists())


if __name__ == "__main__":
    unittest.main()
