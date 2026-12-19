import unittest
from construction_packets import batch
class PacketTests(unittest.TestCase):
    def test_batch(self):
        p=[dict(message_id=str(i),status="READY",approval_required=False,action_class="ORDINARY") for i in range(45)]
        p[0]["dependencies"]=["missing"]
        r=batch(p,capacity=15)
        self.assertEqual(len(r["selected"]),15)
        self.assertIn("0",r["deferred"])
        self.assertEqual(len(r["deferred"]),30)
