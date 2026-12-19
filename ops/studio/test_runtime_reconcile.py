import unittest
from ops.studio.runtime_reconcile import RevisionObserver
from ops.studio.runtime_wake import WakeGate

class RevisionTests(unittest.TestCase):
    def test_deduplication(self):
        gate = WakeGate()
        observer = RevisionObserver(gate)
        self.assertTrue(observer.observe("revision-a"))
        self.assertFalse(observer.observe("revision-a"))
        self.assertTrue(observer.observe("revision-b"))
        self.assertEqual(gate.snapshot(), 2)

    def test_missing_revision(self):
        gate = WakeGate()
        with self.assertRaises(ValueError):
            RevisionObserver(gate).observe("")
        self.assertEqual(gate.snapshot(), 0)
