import unittest
from scale_capacity import adjust, balance

class CapacityTests(unittest.TestCase):
    def samples(self,status="passed",seconds=10):
        return [dict(evidence_ref=str(i),status=status,seconds=seconds) for i in range(12)]
    def test_growth_and_ceiling(self):
        self.assertEqual(adjust(6,9,self.samples(),10),7)
        self.assertEqual(adjust(6,6,self.samples(),10),6)
        self.assertEqual(adjust(6,9,[],10),6)
    def test_backpressure(self):
        for samples in (self.samples("throttled"),self.samples("failed"),self.samples(seconds=30)):
            self.assertEqual(adjust(6,9,samples,10),3)
    def test_duplicate_evidence(self):
        s=self.samples()
        with self.assertRaises(ValueError): adjust(6,9,s+s,10)
    def test_mixed_load(self):
        tasks=[dict(message_id=str(i),status="READY",approval_required=False,source="github_actions.workflow_run" if i<5 else "production") for i in range(12)]
        limits=dict(workers=6,quota=6,runtime=6)
        selected=balance(tasks,limits)
        self.assertEqual(len(selected),6)
        self.assertEqual(sum(t["source"]=="production" for t in selected),3)
        self.assertEqual(len(balance(tasks[5:],limits)),6)
        self.assertNotIn("0",[t["message_id"] for t in balance(tasks,limits,["0"])])
