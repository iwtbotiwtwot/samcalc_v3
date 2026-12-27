"""Results index and privacy boundary tests (standard library; no service)."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import results_index as ri


class IndexTests(unittest.TestCase):
    def test_collect_export_validate(self):
        with tempfile.TemporaryDirectory() as tmp:
            r = Path(tmp)
            p = r / "peers" / "ONE"
            p.mkdir(parents=True)
            (p / "REPORT.md").write_text("Private report body")
            (p / "proof.txt").write_text("Check 2 + 2")
            (r / "private.txt").write_text("Do not share")
            (p / "results.jsonl").write_text("\n".join([
                json.dumps({"title":"Two plus two", "summary":"equals four",
                            "status":"finding","artifacts":["proof.txt", "../../private.txt"]}),
                json.dumps({"title":"Private question", "summary":"Never export this",
                            "status":"open","artifacts":[]}),
                "malformed"]))
            local = ri.collect(r, {"run_id":"fixture", "duck":"test", "peers":{"ONE":{}},
                                   "finished":"2026-12-27T00:00:00Z"})
            self.assertEqual([x["id"] for x in local["entries"]], ["ONE-1","ONE-2"])
            self.assertEqual(len(local["warnings"]), 2)
            public = ri.export(local, "Contributor", "CC-BY-4.0", ["ONE-1"],
                               links=["ONE-1=https://example.org/proof"])
            ri.validate(public)
            self.assertEqual(public["entries"][0]["evidence"], [
                ri.evidence(p / "proof.txt")])
            dumped = json.dumps(public)
            for excluded in ("Private question", "Never export this", "Private report body",
                             "private.txt", "proof.txt", str(r)):
                self.assertNotIn(excluded, dumped)
            # Tampering invalidates the hash; a freshly sealed unexpected field is invalid too.
            public["entries"][0]["summary"] = "something else"
            with self.assertRaises(ValueError):
                ri.validate(public)
            with self.assertRaises(ValueError):
                ri.validate(local)
            with self.assertRaises(ValueError):
                ri.export(local, "Contributor", "CC0-1.0", ["ONE-1"],
                          links=["ONE-1=file:///etc/passwd"])
            with self.assertRaises(ValueError):
                ri.export(local, "Contributor", "CC0-1.0", ["ONE-9"])

    def test_no_structured_claims(self):
        with tempfile.TemporaryDirectory() as tmp:
            r = Path(tmp)
            local = ri.collect(r, {"run_id":"fixture", "peers":{"TWO":{}}})
            self.assertEqual(local["entries"], [])
            self.assertTrue(local["warnings"])

    def test_export_does_not_overwrite_or_execute(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "result.json"
            path.write_text("keep")
            with self.assertRaises(FileExistsError):
                ri.write_new(path, {"content":"new"})
            self.assertEqual(path.read_text(), "keep")


if __name__ == "__main__":
    unittest.main()
