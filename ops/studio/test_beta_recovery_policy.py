import unittest
from recovery_policy import next_action, independent_ready

class RecoveryTests(unittest.TestCase):
    def test_recovery(self):
        for state, action in [("UNVERIFIED","VERIFY"),("FAILED","REPAIR"),("MISSING_COMPONENT","ACQUIRE"),("BLOCKED","SELECT_INDEPENDENT"),("COMPLETED","SELECT_NEXT"),("CAPACITY_EXHAUSTED","CHECKPOINT")]:
            self.assertEqual(next_action(state),action)
    def test_exhausted(self):
        self.assertEqual(next_action("FAILED",2),"ESCALATE_AND_SELECT_INDEPENDENT")
    def test_independent(self):
        def task(i, **kw):
            return dict(message_id=i,status="READY",approval_required=False,action_class="ORDINARY") | kw
        self.assertEqual([m["message_id"] for m in independent_ready([task("a"),task("b",dependencies=["a"]),task("c"),task("d",approval_required=True)],["a"],[])],["c"])
    def test_unknown(self):
        with self.assertRaises(ValueError):
            next_action("UNKNOWN")
