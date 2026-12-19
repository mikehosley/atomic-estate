import unittest
from construction_cycle import cycle
class CycleTests(unittest.TestCase):
    def test_switch_and_batch(self):
        def lane(i,**kw): return dict(id=i,status="READY",approval_required=False,capacity=15,ready_count=30,completion_per_hour=15,supply_lead_hours=3,ci_wait_hours=0)|kw
        p=[dict(message_id=str(i),lane="b",status="READY",approval_required=False,action_class="ORDINARY") for i in range(30)]
        r=cycle(p,[lane("a",unresolved_dependencies=["x"]),lane("b")],[])
        self.assertEqual(r["routing"]["selection"]["lane"],"b")
        self.assertEqual(len(r["batch"]["selected"]),15)
