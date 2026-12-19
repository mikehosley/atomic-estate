import unittest
from continuous_pull import drain

class ContinuousPullTests(unittest.TestCase):
    def setup_loop(self, count=8):
        self.messages = [{"message_id":str(i),"status":"READY",
            "approval_required":False,"action_class":"ORDINARY",
            "task_ref":{"repository":"mikehosley/atomic-estate"}} for i in range(count)]
        self.bindings = dict.fromkeys((m["message_id"] for m in self.messages),"studio.tests")
        self.finished = []
    def load(self):
        return {"queue_id":"atomic-taxonomy-primary","messages":self.messages},self.bindings
    def claim(self,a):
        return {"status":"REMOTE_CONFIRMED","message_id":a["message_id"]}
    def finish(self,a,l,o):
        self.finished.append(a["message_id"])
        return True
    def run_loop(self,execute=lambda a,l: {"status":"COMPLETED"},**kw):
        args=dict(load=self.load,claim=self.claim,execute=execute,finish=self.finish,
                  available=lambda:True,now=lambda:"2026-12-19T00:00:00Z")
        args.update(kw)
        return drain(**args)
    def test_drains_beyond_batch(self):
        self.setup_loop()
        result=self.run_loop()
        self.assertEqual(len(result["outcomes"]),8)
        self.assertEqual(result["reason"],"no_eligible_work")
    def test_interruption_continues_after_checkpoint(self):
        self.setup_loop(2)
        def execute(a,l):
            if a["message_id"]=="0": raise RuntimeError("interrupted")
            return {"status":"COMPLETED"}
        result=self.run_loop(execute)
        self.assertEqual(self.finished,["0","1"])
        self.assertEqual(result["outcomes"][0]["outcome"]["status"],"INTERRUPTED")
    def test_unconfirmed_claim_never_executes(self):
        self.setup_loop()
        with self.assertRaises(RuntimeError):
            self.run_loop(lambda a,l:self.fail("executed"),claim=lambda a:{"status":"LOCAL"})
    def test_uncertain_checkpoint_stops(self):
        self.setup_loop()
        with self.assertRaises(RuntimeError):
            self.run_loop(finish=lambda a,l,o:False)
    def test_capacity_checkpoint(self):
        self.setup_loop()
        result=self.run_loop(available=lambda:len(self.finished)<2)
        self.assertEqual(result["reason"],"capacity_exhausted")
        self.assertEqual(len(self.finished),2)
