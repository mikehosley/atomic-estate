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

    def test_canonical_bridge(self):
        from helper_desk import project_canonical
        item=dict(message_id="AT-TEST",status="READY",approval_required=False,action_class="ORDINARY",task_ref={"repository":"mikehosley/atomic-estate","path":"ops/jobs/AT-TEST"},idempotency_key="test")
        q=dict(queue_id="atomic-taxonomy-primary",revision=2,messages=[item,dict(item,message_id="AT-HOLD",approval_required=True)])
        r=project_canonical(q)
        self.assertEqual(r["preview"]["blocks"][0][0]["task_id"],"AT-TEST")
        self.assertEqual(r["deferred_message_ids"],["AT-HOLD"])
        self.assertFalse(r["live_assignment"])
        self.assertEqual(q["messages"][0]["status"],"READY")
