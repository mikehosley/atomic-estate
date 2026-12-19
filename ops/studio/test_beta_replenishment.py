import unittest
from native_plan import replenish

class ReplenishmentTests(unittest.TestCase):
    def test_two_channels_and_replacement(self):
        ids = [str(i) for i in range(12)]
        queue = {"queue_id":"atomic-taxonomy-primary","messages":[
            {"message_id":i,"status":"READY","approval_required":False,
             "action_class":"ORDINARY","task_ref":{"repository":"mikehosley/atomic-estate"}}
            for i in ids]}
        bindings = dict.fromkeys(ids,"studio.tests")
        def select(**kw):
            return replenish(queue,bindings,"2026-12-19T00:00:00Z",**kw)
        first = select()
        self.assertEqual([len(v) for v in first["channels"].values()],[3,3])
        self.assertEqual(len(first["reserve"]),3)
        self.assertEqual(first["deferred_count"],3)
        second = select(completed=["0","1","2"],active=["3","4","5"])
        self.assertEqual([p["message_id"] for v in second["channels"].values() for p in v],ids[6:])
        self.assertTrue(second["requires_canonical_claim"])
        queue["messages"][6]["approval_required"]=True
        third = select(completed=ids[:6])
        self.assertEqual(sum(map(len,third["channels"].values())),5)
