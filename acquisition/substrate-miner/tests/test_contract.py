import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class MinerContractTests(unittest.TestCase):
    def test_registry_is_allowlisted_and_discovery_flags_are_explicit(self):
        data = json.loads((ROOT / "sources/source-registry.json").read_text())
        self.assertEqual(data["policy"], "allowlisted_sources_only")
        self.assertTrue(all("full_text_acquisition" in s and "rights_gate" in s for s in data["sources"]))

    def test_only_gutendex_source_allows_text_download(self):
        data = json.loads((ROOT / "sources/source-registry.json").read_text())
        for source in data["sources"]:
            if source["source_id"] != "gutendex-public-domain-us":
                self.assertFalse(source["full_text_acquisition"])

if __name__ == "__main__":
    unittest.main()
