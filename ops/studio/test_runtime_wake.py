import unittest
from ops.studio.runtime_wake import WakeGate
from ops.studio.runtime_service import expedite

class WakeTests(unittest.TestCase):
    def test_notification_before_wait(self):
        gate = WakeGate()
        generation = gate.snapshot()
        gate.notify()
        self.assertTrue(gate.wait(generation))

    def test_shutdown(self):
        gate = WakeGate()
        gate.close()
        self.assertFalse(gate.wait(gate.snapshot()))

    def test_work_arrives_during_drain(self):
        gate, reports = WakeGate(), []
        class Adapter:
            def run(self, execute, available):
                gate.notify()
                return {"reason":"no_eligible_work","outcomes":[]}
        expedite(Adapter(), None, lambda: True, gate,
                 lambda: len(reports) >= 3, reports.append)
        self.assertEqual(len(reports), 3)
