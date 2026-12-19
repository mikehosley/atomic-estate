import unittest
from autoswitch import select
class SwitchTests(unittest.TestCase):
    def test_switch(self):
        def lane(i,**kw): return dict(id=i,status="READY",approval_required=False,capacity=1)|kw
        self.assertEqual(select([lane("a",unresolved_dependencies=["x"]),lane("b")])["lane"],"b")
        self.assertEqual(select([lane("a"),lane("b")],previous="a")["lane"],"b")
        self.assertEqual(select([lane("a")],active=["a"])["action"],"CHECKPOINT")
        self.assertEqual(select([lane("a",approval_required=True)])["action"],"CHECKPOINT")
