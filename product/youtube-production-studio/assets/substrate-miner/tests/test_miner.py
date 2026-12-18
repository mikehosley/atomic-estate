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

    def test_hash_is_sha256(self):
        self.assertEqual(len(MINER.sha256(b"Atomic Estate")), 64)
        self.assertEqual(MINER.sha256(b"Atomic Estate"), MINER.sha256(b"Atomic Estate"))


if __name__ == "__main__":
    unittest.main()
