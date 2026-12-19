import unittest
from helper_desk import recovery_cycle

class RecoveryCycleTests(unittest.TestCase):
    def test_blocked_lane_does_not_stop_independent_lane(self):
        def task(i):
            return dict(message_id=i,status="READY",approval_required=False,action_class="ORDINARY",task_ref={"repository":"mikehosley/atomic-estate","path":"ops/jobs/"+i},idempotency_key=i)
        queue=dict(queue_id="atomic-taxonomy-primary",revision=1,messages=[task("AT-NET-001"),task("AT-NET-002")])
        result=recovery_cycle(queue,[dict(message_id="AT-NET-001",status="FAILED")],dict(workers=1,quota=1,runtime=1))
        self.assertEqual(result["recovery_decisions"][0]["action"],"REPAIR")
        self.assertFalse(result["live_assignment"])
        self.assertFalse(result["execution"]["preview"]["queue_mutated"])
        self.assertEqual(result["execution"]["queue_revision"],1)
