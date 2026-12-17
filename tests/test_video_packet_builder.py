import json, tempfile, unittest
from pathlib import Path
from scripts.build_video_packets import build_packets

class PacketBuilderTests(unittest.TestCase):
    def test_missing_sources_and_rights_block_release(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            registry = root / "registry.json"
            registry.write_text(json.dumps({
                "assembled":"2026-12-17",
                "records":[{
                    "occurrence_key":"G10:1.1:STD:01","occurrence_id":"1.1:STD:01",
                    "grade":"G10","lesson":"1.1","kind":"STD","disposition":"carried",
                    "anchor_id":"WA10ELICO1","anchor_type":"code","anchor_resolution":"RESOLVED",
                    "source_path":"missing.md"
                }]
            }))
            packets = build_packets(root, registry)
            self.assertEqual(len(packets), 1)
            self.assertEqual(packets[0]["status"], "BLOCKED_SOURCE_OR_RIGHTS")
            self.assertEqual(packets[0]["script"], None)
            self.assertEqual(packets[0]["production_gates"]["rights_clearance"], "UNRESOLVED")

    def test_statement_extraction(self):
        from scripts.build_video_packets import extract_statement
        self.assertEqual(extract_statement("**Statement.** Teach clearly.\n\n**Next.**"), "Teach clearly.")

if __name__ == "__main__":
    unittest.main()
