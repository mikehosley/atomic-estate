import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "v2" / "tools" / "process_substrates.py"


class PurgatoryPipelineTests(unittest.TestCase):
    def test_missing_rights_and_unsupported_files_are_held(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sources = root / "sources"
            out = root / "out"
            sources.mkdir()
            (sources / "unreviewed.md").write_text("Unreviewed source text.", encoding="utf-8")
            (sources / "scan.pdf").write_bytes(b"%PDF-placeholder")
            rights = root / "rights.json"
            rights.write_text(json.dumps({"scan.pdf": {\n                "status": "JUDGED_APPROVED", "judge_id": "judge-1",\n                "decision_id": "RIGHTS-PDF-1", "decided_at": "2026-12-17T00:00:00Z",\n                "rationale": "Test fixture approval", "evidence": ["fixture"]\n            }}), encoding="utf-8")
            objectives = root / "objectives.json"
            objectives.write_text(json.dumps([{"id": "OBJ-1", "title": "Source text"}]), encoding="utf-8")

            result = subprocess.run(
                [sys.executable, str(SCRIPT), "--sources", str(sources),
                 "--rights", str(rights), "--objectives", str(objectives),
                 "--out", str(out)],
                capture_output=True, text=True, check=False)
            self.assertEqual(result.returncode, 0, result.stderr)
            purgatory = json.loads((out / "PURGATORY.json").read_text(encoding="utf-8"))
            held = {item["path"]: item["state"] for item in purgatory["items"]}
            self.assertEqual(held["unreviewed.md"], "PURGATORY")
            self.assertEqual(held["scan.pdf"], "ADAPTER_REQUIRED")
            self.assertFalse((out / "supplemental").exists() and
                             list((out / "supplemental").glob("*.md")))

    def test_incomplete_adjudication_cannot_release_volume(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sources, out = root / "sources", root / "out"
            sources.mkdir()
            (sources / "approved.md").write_text("A teaching paragraph.", encoding="utf-8")
            rights = root / "rights.json"
            rights.write_text(json.dumps({"approved.md": {"status": "JUDGED_APPROVED"}}), encoding="utf-8")
            objectives = root / "objectives.json"
            objectives.write_text(json.dumps([{"id": "OBJ-1", "title": "teaching paragraph"}]), encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(SCRIPT), "--sources", str(sources),
                 "--rights", str(rights), "--objectives", str(objectives),
                 "--out", str(out)],
                capture_output=True, text=True, check=False)
            self.assertEqual(result.returncode, 0, result.stderr)
            purgatory = json.loads((out / "PURGATORY.json").read_text(encoding="utf-8"))
            self.assertEqual(purgatory["items"][0]["state"], "PURGATORY")
            self.assertIn("missing adjudication fields", purgatory["items"][0]["hold_reason"])


if __name__ == "__main__":
    unittest.main()

    def test_judged_restricted_is_excluded_and_source_is_unchanged(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sources, out = root / "sources", root / "out"
            sources.mkdir()
            source = sources / "restricted.md"
            original = b"Copyrighted instructional material."
            source.write_bytes(original)
            rights = root / "rights.json"
            rights.write_text(json.dumps({"restricted.md": {
                "status": "JUDGED_RESTRICTED", "judge_id": "judge-1",
                "decision_id": "RIGHTS-3", "decided_at": "2026-12-17T00:00:00Z",
                "rationale": "Permission denied", "evidence": ["case-3"]
            }}), encoding="utf-8")
            objectives = root / "objectives.json"
            objectives.write_text(json.dumps([{"id": "OBJ-1", "title": "instructional material"}]), encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(SCRIPT), "--sources", str(sources),
                 "--rights", str(rights), "--objectives", str(objectives),
                 "--out", str(out)], capture_output=True, text=True, check=False)
            self.assertEqual(result.returncode, 0, result.stderr)
            report = json.loads((out / "processing-report.json").read_text(encoding="utf-8"))
            self.assertEqual(report["counts"]["excluded"], 1)
            self.assertEqual(source.read_bytes(), original)
            self.assertFalse(list((out / "supplemental").glob("*.md")) if (out / "supplemental").exists() else [])
