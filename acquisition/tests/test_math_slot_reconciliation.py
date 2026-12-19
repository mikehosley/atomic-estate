import unittest
from acquisition.tools.reconcile_math_slot_candidates import reconcile

class ReconciliationTests(unittest.TestCase):
    def setUp(self):
        self.records=[
            {"atom_id":"MATH-001","source_path":"atoms/math/one.md","terms":["addition"]},
            {"atom_id":"MATH-002","source_path":"atoms/math/two.md","terms":["subtraction"]},
        ]
    def test_exact_match_reuses_existing_id(self):
        row=reconcile({"candidate_content":"Addition","rights_status":"provisional"},self.records)
        self.assertEqual(row["reconciliation_status"],"exact_match")
        self.assertEqual(row["assigned_atom_id"],"MATH-001")
        self.assertEqual(row["promotion_status"],"blocked_pending_rights_and_content_review")
    def test_no_match_does_not_mint_identity(self):
        row=reconcile({"candidate_content":"prime factorization"},self.records)
        self.assertEqual(row["reconciliation_status"],"no_match")
        self.assertIsNone(row["assigned_atom_id"])
    def test_duplicate_match_is_held(self):
        rows=self.records+[{"atom_id":"MATH-003","source_path":"atoms/math/three.md","terms":["addition"]}]
        row=reconcile({"candidate_content":"addition"},rows)
        self.assertEqual(row["reconciliation_status"],"duplicate_match")
        self.assertIsNone(row["assigned_atom_id"])

if __name__=="__main__": unittest.main()
