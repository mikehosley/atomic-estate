import unittest
from demand_priority import order
class DemandTests(unittest.TestCase):
    def test_deadline(self):
        a=dict(task_ref="a",needed_by="2026-12-20T00:00:00Z")
        b=dict(task_ref="b",needed_by="2026-12-19T00:00:00Z")
        self.assertEqual(order([a,b]),[b,a])
