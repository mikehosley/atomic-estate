import unittest
from construction_monitor import canonical_capacity_report
from continuous_pull import drain

class CapacityWiringTests(unittest.TestCase):
    def test_collision_does_not_stop_independent_work(self):
        messages=[{"message_id":i,"status":"READY","approval_required":False,
                   "action_class":"ORDINARY","task_ref":{"repository":"mikehosley/atomic-estate"}}
                  for i in ("a","b")]
        events=[]
        result=drain(lambda:({"queue_id":"atomic-taxonomy-primary","messages":messages},
                            {"a":"studio.tests","b":"studio.tests"}),
                     lambda a:None if a["message_id"]=="a" else
                       {"status":"REMOTE_CONFIRMED","message_id":"b"},
                     lambda a,l:{"status":"COMPLETED"},lambda a,l,o:True,
                     lambda:True,lambda:"2026-12-19T12:00:00Z",observe=events.append)
        self.assertEqual([e["status"] for e in events],
                         ["CLAIM_CONFLICT","CHECKPOINT_CONFIRMED"])
        self.assertEqual(len(result["outcomes"]),1)
    def test_durable_bi_does_not_invent_missing_metrics(self):
        event={"event_id":"a","acknowledgement":"COMPLETED","evidence_ref":"fixture"}
        result=canonical_capacity_report([event])
        self.assertEqual(result["counts"],{"COMPLETED":1})
        self.assertIsNone(result["collision_count"])
        with self.assertRaises(ValueError): canonical_capacity_report([event,event])
