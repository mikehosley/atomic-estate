import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).parents[1] / "scripts" / "youtube_acquire.py"
spec = importlib.util.spec_from_file_location("youtube_acquire", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class AcquisitionContractTests(unittest.TestCase):
    def test_record_is_metadata_only_and_unreviewed(self):
        record = module.record_for({
            "id": "abc123",
            "title": "Fractions",
            "subtitles": {"en": [{}]},
            "automatic_captions": {"ar": [{}]},
        }, "fractions", "2026-12-18T00:00:00+00:00")
        self.assertEqual(record["record_type"], "youtube_video_metadata")
        self.assertFalse(record["media_downloaded"])
        self.assertEqual(record["rights_status"], "UNREVIEWED")
        self.assertEqual(record["use_policy"], "DISCOVERY_AND_REFERENCE_ONLY")
        self.assertEqual(record["caption_languages_available"]["creator_provided"], ["en"])
        self.assertEqual(record["caption_languages_available"]["auto_generated"], ["ar"])

    def test_hash_is_stable(self):
        payload = b"atomic-estate"
        self.assertEqual(module.sha256_bytes(payload), module.sha256_bytes(payload))
        self.assertEqual(len(module.sha256_bytes(payload)), 64)

if __name__ == "__main__":
    unittest.main()
