import unittest
from helper_desk import assign
class HelperDeskTests(unittest.TestCase):
    def test_assign_blocks(self):
        q=[dict(mode="synthetic",status="READY",canonical_task_id=str(i),tool="studio.echo") for i in range(45)]
        r=assign(q)
        self.assertEqual([len(b) for b in r["blocks"]],[15,15,15])
        self.assertFalse(r["queue_mutated"])
    def test_exclude_live(self):
        self.assertEqual(assign([dict(mode="live",status="READY")])["blocks"],[])
