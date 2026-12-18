import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "mine.py"
SPEC = importlib.util.spec_from_file_location("studio_substrate_miner", SCRIPT)
MINER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MINER)


class StudioSubstrateMinerTests(unittest.TestCase):
    def test_registry_separates_full_text_and_discovery_only_sources(self):
        registry = json.loads((SCRIPT.parent / "source-registry.json").read_text())
        sources = {item["source_id"]: item for item in registry["sources"]}
        self.assertTrue(sources["gutendex-pg"]["full_text_acquisition"])
        self.assertFalse(sources["en-wikisource"]["full_text_acquisition"])
        self.assertFalse(sources["ar-wikisource"]["full_text_acquisition"])
        qdl = sources["qdl-arabic-math"]
        self.assertEqual(qdl["adapter"], "qdl")
        self.assertGreaterEqual(len(qdl["seed_records"]), 5)
        self.assertTrue(all(seed.get("manifest_url") and seed.get("rights_evidence") for seed in qdl["seed_records"]))

    @patch.object(MINER, "get_json")
    def test_gutendex_discovery_records_rights_and_does_not_download(self, get_json):
        get_json.return_value = {
            "results": [{
                "id": 123,
                "title": "An Elementary Arithmetic",
                "authors": [{"name": "A. Author"}],
                "subjects": ["Arithmetic"],
                "bookshelves": [],
                "languages": ["en"],
                "copyright": False,
                "formats": {"text/plain; charset=utf-8": "https://www.gutenberg.org/cache/epub/123/pg123.txt"},
            }],
            "next": None,
        }
        with tempfile.TemporaryDirectory() as tmp:
            rows = MINER.discover_gutendex("arithmetic", 10, False, Path(tmp))
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["rights_status"], "US_PUBLIC_DOMAIN_CANDIDATE")
            self.assertFalse(rows[0]["content_acquired"])
            self.assertFalse((Path(tmp) / "quarantine").exists())

    def test_iiif_v2_and_v3_canvas_parsing(self):
        v2 = {"sequences": [{"canvases": [{"images": [{"resource": {"service": {"@id": "https://www.qdl.qa/iiif/image/abc"}}}]}]}]}
        v3 = {"items": [{"items": [{"items": [{"body": {"service": [{"id": "https://www.qdl.qa/iiif/image/xyz"}]}}]}]}]}
        self.assertEqual(len(MINER.iiif_canvases(v2)), 1)
        self.assertEqual(MINER.iiif_image_service(MINER.iiif_canvases(v2)[0]), "https://www.qdl.qa/iiif/image/abc")
        self.assertEqual(MINER.iiif_image_service(MINER.iiif_canvases(v3)[0]), "https://www.qdl.qa/iiif/image/xyz")

    @patch.object(MINER, "download_asset")
    @patch.object(MINER, "get_json")
    def test_qdl_acquires_bounded_iiif_pages_and_keeps_them_quarantined(self, get_json, download_asset):
        get_json.return_value = {"sequences": [{"canvases": [
            {"images": [{"resource": {"service": {"@id": "https://www.qdl.qa/iiif/a"}}}]},
            {"images": [{"resource": {"service": {"@id": "https://www.qdl.qa/iiif/b"}}}]}
        ]}]}
        def fake_download(url, target, allowed_hosts, max_bytes=0):
            return {"content_acquired": True, "content_path": str(target),
                    "content_sha256": "a"*64, "content_bytes": 123}
        download_asset.side_effect = fake_download
        source = {"source_id": "qdl-arabic-math", "pilot_pages_per_record": 2, "seed_records": [{
            "record_id": "test", "title": "Arabic arithmetic", "record_url": "https://www.qdl.qa/record",
            "manifest_url": "https://www.qdl.qa/manifest", "subjects": ["arithmetic"],
            "rights_evidence": "QDL says Public Domain"
        }]}
        with tempfile.TemporaryDirectory() as tmp:
            rows = MINER.discover_qdl(source, "Arabic mathematics", 5, True, Path(tmp))
        self.assertEqual(len(rows), 1)
        self.assertTrue(rows[0]["content_acquired"])
        self.assertEqual(len(rows[0]["acquired_pages"]), 2)
        self.assertEqual(rows[0]["reuse_status"], "HOLD_FOR_HUMAN_REVIEW")

    def test_math_candidates_receive_shared_language_neutral_tags(self):
        record = {
            "title": "An Elementary Arithmetic",
            "subjects": ["Fractions", "Multiplication"],
            "languages": ["en"],
            "query": "arithmetic",
            "asset_type": "source_text_candidate",
            "rights_status": "US_PUBLIC_DOMAIN_CANDIDATE",
            "content_acquired": False,
        }
        tagged = MINER.apply_domain_tags(record)
        self.assertEqual(tagged["domain_classification"], "mathematics")
        self.assertIn("number_and_operations", tagged["tags"]["topics"])
        self.assertEqual(tagged["tags"]["source_language"], ["en"])
        self.assertEqual(tagged["tags"]["domain"], ["mathematics"])

    def test_non_math_candidates_are_not_forced_into_math_domain(self):
        record = {"title": "English Grammar", "subjects": ["Language"], "query": "grammar"}
        self.assertNotIn("domain_classification", MINER.apply_domain_tags(record))

    def test_hash_is_sha256(self):
        self.assertEqual(len(MINER.sha256(b"Atomic Estate")), 64)
        self.assertEqual(MINER.sha256(b"Atomic Estate"), MINER.sha256(b"Atomic Estate"))


if __name__ == "__main__":
    unittest.main()
