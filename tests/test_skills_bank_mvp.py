import json, tempfile, unittest
from pathlib import Path
from scripts.build_skills_bank_mvp import build, atom_payload, markdown_statement

class SkillsBankMVPTests(unittest.TestCase):
    def test_markdown_statement_is_extracted_without_rewriting(self):
        raw = "---\nid: A1\n---\n\n# A1\n\n**Statement.** Read the words.\n\n**Characteristics.** Details."
        self.assertEqual(markdown_statement(raw), "Read the words.")

    def test_missing_source_is_reported_and_not_fabricated(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "index").mkdir()
            (root / "containers").mkdir()
            (root / "index/atom-address-registry-2026-12-17.json").write_text(json.dumps({
                "assembled":"2026-12-17","record_count":1,
                "records":[{"atom_id":"A1","source_path":"atoms/missing.md","record_profile":"source_native_markdown","family":"ELAP","level":"Year 1"}],
                "identity_conflicts":[]
            }))
            (root / "containers/manifest.json").write_text(json.dumps({"population":{},"files":[]}))
            result = build(root)
            self.assertEqual(result["summary"]["atom_source_gaps"], 1)
            self.assertFalse(result["silos"][0]["atoms"][0]["source_exists"])
            self.assertIsNone(result["silos"][0]["atoms"][0]["source_statement"])

    def test_existing_atom_identity_is_preserved(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            (root/"atoms").mkdir()
            (root/"index").mkdir()
            (root/"containers").mkdir()
            atom=root/"atoms/a.md"
            atom.write_text("---\nid: WA1ELAP1\nlevel: Year 1\nfamily: ELAP\n---\n\n**Statement.** Segment spoken words.")
            row={"atom_id":"WA1ELAP1","source_path":"atoms/a.md","record_profile":"source_native_markdown","family":"ELAP","level":"Year 1"}
            payload=atom_payload(root,row)
            self.assertEqual(payload["atom_id"],"WA1ELAP1")
            self.assertEqual(payload["source_statement"],"Segment spoken words.")

if __name__ == "__main__":
    unittest.main()
