import copy
import json
import unittest
from pathlib import Path
from scripts.validation.validate_snippet_attribution import validate_snippet

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / "governance/schemas/snippet.schema.json").read_text(encoding="utf-8"))

def base_record():
    return {
        "snippet_id":"SNP-TST-000001",
        "snippet_type":"text",
        "schema_version":"0.3.1",
        "status":"draft",
        "created_at":"2026-12-18T00:00:00Z",
        "payload_ref":{"ref_type":"OTHER","ref_id":"fixture:payload"},
        "attribution":{"assessment_state":"unknown"},
        "signaling":{
            "mode":"passive",
            "origin_signal_ref":{"ref_type":"SIGNAL","ref_id":"SIG-TST-000001"},
            "intention":{"verb":"observe","purpose":"Synthetic test fixture"},
            "routing_disposition":"observe"
        }
    }

class SnippetAttributionTests(unittest.TestCase):
    def test_unknown_author_is_valid_and_explicit(self):
        validate_snippet(base_record(), SCHEMA)

    def test_legacy_code_is_preserved_as_opaque_string(self):
        record = base_record()
        record["attribution"] = {
            "assessment_state":"unknown",
            "legacy_author_refs":[{
                "system_namespace":"legacy-author-system-v1",
                "code_value":"  Ab-001/x  ",
                "source_ref":{"ref_type":"OTHER","ref_id":"fixture:source"},
                "semantic_status":"unverified"
            }]
        }
        validate_snippet(record, SCHEMA)
        self.assertEqual(record["attribution"]["legacy_author_refs"][0]["code_value"], "  Ab-001/x  ")

    def test_attributed_without_evidence_reference_is_rejected(self):
        record = base_record()
        record["attribution"] = {"assessment_state":"attributed"}
        with self.assertRaises(Exception):
            validate_snippet(record, SCHEMA)

    def test_explicit_author_assertion_is_valid(self):
        record = base_record()
        record["attribution"] = {
            "assessment_state":"attributed",
            "assertions":[{
                "agent_ref":{"ref_type":"PERSON","ref_id":"person:fixture"},
                "role":"author",
                "basis":"explicit_source_statement",
                "confidence":"high"
            }]
        }
        validate_snippet(record, SCHEMA)

    def test_legacy_code_cannot_be_snippet_identity(self):
        record = base_record()
        record["attribution"] = {
            "assessment_state":"attributed",
            "legacy_author_refs":[{
                "system_namespace":"legacy",
                "code_value":"SNP-TST-000001",
                "semantic_status":"verified",
                "source_ref":{"ref_type":"OTHER","ref_id":"fixture:source"}
            }]
        }
        with self.assertRaises(ValueError):
            validate_snippet(record, SCHEMA)

    def test_disputed_attribution_requires_explanation_or_evidence(self):
        record = base_record()
        record["attribution"] = {"assessment_state":"disputed"}
        with self.assertRaises(ValueError):
            validate_snippet(record, SCHEMA)

    def test_unattributed_state_cannot_claim_an_author(self):
        record = base_record()
        record["attribution"] = {
            "assessment_state":"unattributed",
            "assertions":[{
                "agent_ref":{"ref_type":"PERSON","ref_id":"person:fixture"},
                "role":"author",
                "basis":"explicit_source_statement"
            }]
        }
        with self.assertRaises(ValueError):
            validate_snippet(record, SCHEMA)

if __name__ == "__main__":
    unittest.main()
