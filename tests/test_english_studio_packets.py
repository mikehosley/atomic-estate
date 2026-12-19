import json
import tempfile
import unittest
from pathlib import Path

from scripts.validate_english_studio_packets import (
    build_recording_slate,
    validate_packet,
)


class EnglishStudioPacketTests(unittest.TestCase):
    def _fixture(self, root: Path) -> Path:
        (root / "studio/english/packets/TEST").mkdir(parents=True)
        (root / "source.md").write_text("source", encoding="utf-8")
        (root / "script.md").write_text("narration", encoding="utf-8")
        packet = {
            "packet_id": "TEST-001",
            "product": "English Masterclass",
            "subject": "English",
            "grade": "Year 1",
            "lesson_id": "TEST",
            "lesson_title": "Test lesson",
            "atom_ids": ["ATOM-TEST-001"],
            "source_paths": ["source.md"],
            "script_path": "script.md",
            "scene_count": 1,
            "scenes": [{"scene_id": "SC-01", "title": "Open"}],
            "recording_scope": "INTERNAL_PILOT_ONLY",
            "studio_status": "STUDIO_READY",
            "commercial_release_status": "HOLD",
            "media_policy": {
                "third_party_media": "EXCLUDED",
                "music": "NONE"
            },
            "gates": {"source_integrity": "PASS"},
            "recording_handoff": {"audio_capture": "isolated narration"},
            "version": "1.0.0"
        }
        path = root / "studio/english/packets/TEST/packet.json"
        path.write_text(json.dumps(packet), encoding="utf-8")
        return path

    def test_complete_internal_pilot_packet_validates(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = self._fixture(root)
            self.assertEqual(validate_packet(root, path), [])
            slate = build_recording_slate(root, [path])
            self.assertEqual(slate["packet_count"], 1)
            self.assertEqual(slate["recording_items"][0]["packet_id"], "TEST-001")

    def test_missing_source_blocks_packet(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = self._fixture(root)
            packet = json.loads(path.read_text(encoding="utf-8"))
            packet["source_paths"] = ["missing-source.md"]
            path.write_text(json.dumps(packet), encoding="utf-8")
            errors = validate_packet(root, path)
            self.assertTrue(any("missing source file" in error for error in errors))

    def test_duplicate_scene_ids_block_packet(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = self._fixture(root)
            packet = json.loads(path.read_text(encoding="utf-8"))
            packet["scenes"].append({"scene_id": "SC-01", "title": "Duplicate"})
            packet["scene_count"] = 2
            path.write_text(json.dumps(packet), encoding="utf-8")
            errors = validate_packet(root, path)
            self.assertTrue(any("must be unique" in error for error in errors))

    def test_unresolved_gate_blocks_packet(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = self._fixture(root)
            packet = json.loads(path.read_text(encoding="utf-8"))
            packet["gates"]["rights"] = "UNRESOLVED"
            path.write_text(json.dumps(packet), encoding="utf-8")
            errors = validate_packet(root, path)
            self.assertTrue(any("blocking gate rights" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
