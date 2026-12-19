"""Exercise canonical transactions in an isolated GitHub Actions checkout.

Read-only CI: no live claims, no main writes, no provider impersonation.
The Actions run identity is evidence provenance, not a policy principal.
"""
import os
import unittest
from canonical_adapter import CanonicalAdapter


class AdapterIntegration(unittest.TestCase):
    def test_continuous_transactions(self):
        import pathlib, sys
        sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "message-routing"))
        import engine
        actor = "ai-worker"
        stamp = "2026-12-19T12:00:00Z"
        messages = [{"message_id":str(i),"status":"READY","destination":actor,
            "business_function":"STUDIO","approval_required":False,
            "action_class":"ORDINARY","board_signal":"READY","attempt_count":0,
            "max_attempts":2,"not_before":stamp,
            "task_ref":{"repository":"mikehosley/atomic-estate","path":"ops/jobs/"+str(i)}}
            for i in range(8)]
        queue = {"queue_id":"atomic-taxonomy-primary","revision":0,"messages":messages}
        workers = {"workers":[{"worker_id":actor,"enabled":True,
            "allowed_transitions":["LEASED","ACKNOWLEDGED","RETRY_WAIT"],
            "business_functions":["STUDIO"]}]}
        def snapshot():
            return str(queue["revision"]),queue
        def transact(base,mid,target,principal,**kwargs):
            nonlocal queue
            self.assertEqual(base,str(queue["revision"]))
            queue,event = engine.transition(queue,workers,mid,target,principal,
                                             queue["revision"],**kwargs)
            return {"status":"REMOTE_CONFIRMED","event":event}
        adapter=CanonicalAdapter(snapshot,transact,lambda:actor,
                                  dict.fromkeys(map(str,range(8)),"studio.tests"),lambda:stamp)
        result=adapter.run(lambda a,l:{"status":"COMPLETED",
                           "evidence_ref":"fixture:"+a["message_id"]},lambda:True)
        self.assertEqual(len(result["outcomes"]),8)
        self.assertEqual(queue["revision"],16)
        self.assertTrue(all(m["status"]=="ACKNOWLEDGED" for m in queue["messages"]))

if __name__ == "__main__":
    unittest.main()
