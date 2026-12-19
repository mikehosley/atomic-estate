import unittest
from scale_capacity import recovery_decision, feedback

class CapacityRecoveryTests(unittest.TestCase):
    def test_collision_releases_capacity(self):
        self.assertEqual(recovery_decision("CLAIM_CONFLICT"),
                         {"action":"REFRESH","release_slot":True})
    def test_uncertain_lease_never_released(self):
        for state in ("INTERRUPTED","CHECKPOINT_UNCERTAIN","LEASE_EXPIRED"):
            self.assertFalse(recovery_decision(state)["release_slot"])
    def test_confirmed_checkpoint_replenishes(self):
        self.assertTrue(recovery_decision("CHECKPOINT_CONFIRMED")["release_slot"])
    def test_verification_does_not_idle_independent_capacity(self):
        self.assertEqual(recovery_decision("VERIFICATION_PENDING")["action"],"SELECT_INDEPENDENT")
    def test_feedback(self):
        e={"event_id":"a","status":"CLAIM_CONFLICT","seconds":0.2}
        self.assertEqual(feedback([e])["elapsed_seconds"],{"CLAIM_CONFLICT":0.2})
        with self.assertRaises(ValueError): feedback([e,e])
