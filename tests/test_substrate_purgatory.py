import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "v2" / "tools" / "process_substrates.py"
sys.path.insert(0, str(SCRIPT.parent))
from substrate_extractors import extract_blocks


class PurgatoryPipelineTests(unittest.TestCase):
    def run_pipeline(self, sources, rights_data, root):
        rights = root / "rights.json"
        rights.write_text(json.dumps(rights_data), encoding="utf-8")
        objectives = root / "objectives.json"
        objectives.write_text(json.dumps([{"id": "OBJ-1", "title": "Source teaching evidence"}]), encoding="utf-8")
        out = root / "out"
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "--sources", str(sources),
             "--rights", str(rights), "--objectives", str(objectives),
             "--out", str(out)], capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 0, result.stderr)
        return out

    def test_missing_rights_and_unsupported_files_are_held(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sources = root / "sources"
            sources.mkdir()
            (sources / "unreviewed.md").write_text("Unreviewed source text.", encoding="utf-8")
            (sources / "scan.odt").write_bytes(b"%PDF-placeholder")
            approved = {"status": "JUDGED_APPROVED", "judge_id": "judge-1",
                        "decision_id": "RIGHTS-PDF-1", "decided_at": "2026-12-17T00:00:00Z",
                        "rationale": "Test fixture approval", "evidence": ["fixture"],
                        "rights_status": "licensed_internal"}
            out = self.run_pipeline(sources, {"scan.odt": approved}, root)
            purgatory = json.loads((out / "PURGATORY.json").read_text(encoding="utf-8"))
            held = {item["path"]: item["state"] for item in purgatory["items"]}
            self.assertEqual(held["unreviewed.md"], "PURGATORY")
            self.assertEqual(held["scan.odt"], "ADAPTER_REQUIRED")
            unsupported = next(item for item in purgatory["items"] if item["path"] == "scan.odt")
            self.assertIn("unsupported format", unsupported["hold_reason"])

    def test_image_only_pdf_is_held_when_extractor_returns_no_text(self):
        from pypdf import PdfWriter
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sources = root / "sources"
            sources.mkdir()
            pdf_path = sources / "scan.pdf"
            writer = PdfWriter()
            writer.add_blank_page(width=612, height=792)
            with pdf_path.open("wb") as handle:
                writer.write(handle)
            decision = {"status": "JUDGED_APPROVED", "judge_id": "judge-1",
                        "decision_id": "RIGHTS-SCAN-1", "decided_at": "2026-12-17T00:00:00Z",
                        "rationale": "Fixture approval only", "evidence": ["fixture"],
                        "rights_status": "licensed_internal"}
            out = self.run_pipeline(sources, {"scan.pdf": decision}, root)
            purgatory = json.loads((out / "PURGATORY.json").read_text(encoding="utf-8"))
            self.assertEqual(len(purgatory["items"]), 1)
            self.assertEqual(purgatory["items"][0]["state"], "PURGATORY")
            self.assertIn("no instructional text", purgatory["items"][0]["hold_reason"])
            report = json.loads((out / "processing-report.json").read_text(encoding="utf-8"))
            self.assertEqual(report["counts"]["processed"], 0)
            self.assertEqual(report["counts"]["purgatory"], 1)

    def test_missing_rights_classification_cannot_release_volume(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sources = root / "sources"
            sources.mkdir()
            (sources / "lesson.md").write_text("Approved text without a rights class.", encoding="utf-8")
            decision = {"status": "JUDGED_APPROVED", "judge_id": "judge-1",
                        "decision_id": "RIGHTS-NO-CLASS", "decided_at": "2026-12-17T00:00:00Z",
                        "rationale": "Fixture decision", "evidence": ["fixture"]}
            out = self.run_pipeline(sources, {"lesson.md": decision}, root)
            purgatory = json.loads((out / "PURGATORY.json").read_text(encoding="utf-8"))
            self.assertEqual(purgatory["items"][0]["state"], "PURGATORY")
            self.assertIn("rights_status", purgatory["items"][0]["hold_reason"])
            report = json.loads((out / "processing-report.json").read_text(encoding="utf-8"))
            self.assertEqual(report["counts"]["processed"], 0)

    def test_approved_decision_cannot_claim_restricted_rights(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sources = root / "sources"
            sources.mkdir()
            (sources / "restricted.md").write_text("Restricted material.", encoding="utf-8")
            decision = {"status": "JUDGED_APPROVED", "judge_id": "judge-1",
                        "decision_id": "RIGHTS-CONFLICT", "decided_at": "2026-12-17T00:00:00Z",
                        "rationale": "Conflicting fixture", "evidence": ["fixture"],
                        "rights_status": "restricted"}
            out = self.run_pipeline(sources, {"restricted.md": decision}, root)
            purgatory = json.loads((out / "PURGATORY.json").read_text(encoding="utf-8"))
            self.assertEqual(purgatory["items"][0]["state"], "PURGATORY")
            self.assertIn("cannot carry rights_status=restricted", purgatory["items"][0]["hold_reason"])

    def test_incomplete_adjudication_cannot_release_volume(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sources = root / "sources"
            sources.mkdir()
            (sources / "approved.md").write_text("A teaching paragraph.", encoding="utf-8")
            out = self.run_pipeline(sources, {"approved.md": {"status": "JUDGED_APPROVED"}}, root)
            purgatory = json.loads((out / "PURGATORY.json").read_text(encoding="utf-8"))
            self.assertEqual(purgatory["items"][0]["state"], "PURGATORY")
            self.assertIn("missing adjudication fields", purgatory["items"][0]["hold_reason"])

    def test_judged_restricted_is_excluded_and_source_is_unchanged(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sources = root / "sources"
            sources.mkdir()
            source = sources / "restricted.md"
            original = b"Copyrighted instructional material."
            source.write_bytes(original)
            decision = {"status": "JUDGED_RESTRICTED", "judge_id": "judge-1",
                        "decision_id": "RIGHTS-3", "decided_at": "2026-12-17T00:00:00Z",
                        "rationale": "Permission denied", "evidence": ["case-3"],
                        "rights_status": "restricted"}
            out = self.run_pipeline(sources, {"restricted.md": decision}, root)
            report = json.loads((out / "processing-report.json").read_text(encoding="utf-8"))
            self.assertEqual(report["counts"]["excluded"], 1)
            self.assertEqual(source.read_bytes(), original)

    def test_html_adapter_preserves_heading_and_ignores_script(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "lesson.html"
            path.write_text("<h1>Lesson One</h1><p>Teach evidence.</p><script>secret()</script>",
                            encoding="utf-8")
            blocks = extract_blocks(path)
            self.assertEqual(len(blocks), 1)
            self.assertEqual(blocks[0]["text"], "Teach evidence.")
            self.assertEqual(blocks[0]["location"]["section_path"], ["Lesson One"])

    def test_markdown_adapter_retains_paragraph_coordinates(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "lesson.md"
            path.write_text("# Heading\n\nFirst paragraph.\n\nSecond paragraph.", encoding="utf-8")
            blocks = extract_blocks(path)
            self.assertEqual([b["location"]["paragraph_index"] for b in blocks], [1, 2])


if __name__ == "__main__":
    unittest.main()
