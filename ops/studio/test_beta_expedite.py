import unittest
from beta_expedite import execute_blocks
def req(i,**kwargs):
    return dict(mode="synthetic",canonical_task_id=str(i),tool="studio.echo",**kwargs)
class ExpediteTests(unittest.TestCase):
    def test_three_blocks(self):
        r=execute_blocks([req(i) for i in range(45)])
        self.assertEqual([len(b) for b in r["blocks"]],[15,15,15])
    def test_skip_blocked(self):
        r=execute_blocks([req(0,depends_on=["missing"])]+[req(i) for i in range(1,31)])
        self.assertEqual([len(b) for b in r["blocks"]],[15,15])
        self.assertEqual(r["deferred"],1)
    def test_dependency(self):
        r=execute_blocks([req(2,depends_on=["1"]),req(1)])
        self.assertEqual(r["deferred"],0)
        self.assertEqual(len(r["blocks"]),2)
