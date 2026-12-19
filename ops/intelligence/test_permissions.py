import unittest
from validate_permissions import validate, validate_review_record
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]
ROLES = json.loads((ROOT / "ops/intelligence/ROLES.json").read_text())
WORKERS = json.loads((ROOT / "ops/message-routing/workers.json").read_text())

class PermissionContractTests(unittest.TestCase):
    def test_baseline_pairing(self):
        self.assertEqual(validate(ROLES, WORKERS), [])
    def test_unknown_worker_rejected(self):
        changed = json.loads(json.dumps(ROLES))
        changed["roles"][0]["worker_id"] = "ghost"
        self.assertTrue(any("enabled worker" in e for e in validate(changed, WORKERS)))
    def test_auditor_is_read_only(self):
        changed = json.loads(json.dumps(ROLES))
        next(r for r in changed["roles"] if r["role_id"] == "quality_auditor")["queue_write"] = True
        self.assertTrue(any("cannot write queue" in e for e in validate(changed, WORKERS)))
    def test_assetos_exclusion_is_mandatory(self):
        changed = json.loads(json.dumps(ROLES))
        changed["isolation"]["excluded"] = False
        self.assertTrue(any("AssetOS" in e for e in validate(changed, WORKERS)))
    def test_author_cannot_audit_own_work(self):
        record = {"author_role":"technical_engineer","reviewer_role":"technical_engineer","evidence_refs":["commit:abc"],"verdict":"PASS"}
        self.assertTrue(any("distinct" in e for e in validate_review_record(record)))
    def test_review_requires_evidence(self):
        record = {"author_role":"technical_engineer","reviewer_role":"quality_auditor","evidence_refs":[],"verdict":"PASS"}
        self.assertTrue(any("evidence" in e for e in validate_review_record(record)))

if __name__ == "__main__":
    unittest.main()
