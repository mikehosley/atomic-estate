import unittest
from construction_monitor import assess
class MonitorTests(unittest.TestCase):
    def test_evidence(self):
        r=assess([dict(message_id="a",attempt=1,status="passed"),dict(message_id="b",attempt=1,status="failed",evidence_ref="fixture")])
        self.assertEqual(r["pending"],1)
        self.assertTrue(r["repair_required"])
