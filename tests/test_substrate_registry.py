import hashlib, tempfile, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "v2" / "tools"))
from substrate_registry import register_volume, write_registry

class SubstrateAnchorRegistryTests(unittest.TestCase):
    def test_snapshot_anchor_reconstruction_and_source_immutability(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "lesson.md"
            original = b"# Lesson\n\nTeach students to cite evidence.\n"
            source.write_bytes(original)
            digest = hashlib.sha256(original).hexdigest()
            blocks = [{"sequence": 1, "text": "Teach students to cite evidence.",
                "location": {"section_path": ["Lesson"], "paragraph_index": 1},
                "extraction_method": "markdown-block"}]
            decision = {"status": "JUDGED_APPROVED", "decision_id": "RIGHTS-1",
                "judge_id": "reviewer-1", "rights_status": "licensed_internal"}
            out = root / "build"
            substrate, anchors, records = register_volume(source, "lesson.md", digest, blocks, decision, out)
            write_registry(out, [substrate], anchors, records)
            from validate_substrate_registry import validate
            schema_root = Path(__file__).resolve().parents[1] / "v2" / "schemas"
            self.assertEqual(validate(out, schema_root), [])
            self.assertEqual(source.read_bytes(), original)
            snapshot = Path(substrate["storage_uri"].replace("file://", ""))
            self.assertTrue(snapshot.exists())
            self.assertEqual(hashlib.sha256(snapshot.read_bytes()).hexdigest(), substrate["sha256"])
            self.assertEqual(anchors[0]["substrate_sha256"], digest)
            self.assertEqual(anchors[0]["text_sha256"], hashlib.sha256(records[0]["text"].encode()).hexdigest())
            self.assertEqual(anchors[0]["location"]["extraction_sequence"], 1)
            self.assertNotIn("page_start", anchors[0]["location"])
            self.assertEqual(records[0]["anchor_id"], anchors[0]["anchor_id"])
            extraction_path = Path(anchors[0]["extraction_artifact_uri"].replace("file://", ""))
            extracted_text = extraction_path.read_text(encoding="utf-8")
            start = anchors[0]["location"]["char_offset_start"]
            end = anchors[0]["location"]["char_offset_end"]
            reconstructed = extracted_text[start:end]
            self.assertEqual(reconstructed, records[0]["text"])
            self.assertEqual(hashlib.sha256(reconstructed.encode("utf-8")).hexdigest(), anchors[0]["text_sha256"])

    def test_stable_ids_and_snapshot_deduplication(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "one.txt"
            source.write_text("One source paragraph.", encoding="utf-8")
            raw = source.read_bytes()
            digest = hashlib.sha256(raw).hexdigest()
            blocks = [{"sequence": 1, "text": "One source paragraph.", "location": {}, "extraction_method": "utf8-paragraph"}]
            decision = {"decision_id": "R-2", "judge_id": "J-2", "rights_status": "licensed_internal"}
            out = root / "build"
            a = register_volume(source, "one.txt", digest, blocks, decision, out)
            b = register_volume(source, "one.txt", digest, blocks, decision, out)
            self.assertEqual(a[0]["substrate_id"], b[0]["substrate_id"])
            self.assertEqual(a[1][0]["anchor_id"], b[1][0]["anchor_id"])

    def test_changed_source_fails_closed_before_snapshot(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "changed.txt"
            source.write_text("changed", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "source changed"):
                register_volume(source, "changed.txt", "0" * 64, [], {"decision_id": "R", "judge_id": "J"}, root / "out")

if __name__ == "__main__":
    unittest.main()