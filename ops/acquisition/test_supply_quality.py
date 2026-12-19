import unittest
from supply_quality import assess

class SupplyQualityTests(unittest.TestCase):
    def test_complete_requires_verification(self):
        d=dict(task_ref="test",source_ref="fixture",version="1",rights_or_license="MIT",evidence_ref="synthetic")
        r=assess(d,d)
        self.assertEqual(r["status"],"verification_required")
        self.assertFalse(r["release_authorized"])

    def test_missing(self):
        self.assertEqual(assess({"task_ref":"test"},{"task_ref":"test"})["status"],"repair_required")

    def test_wrong_task(self):
        self.assertIn("task_mismatch",assess({"task_ref":"a"},{"task_ref":"b"})["errors"])
