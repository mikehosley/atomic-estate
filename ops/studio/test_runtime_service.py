import unittest
from ops.studio.runtime_service import serve

class RuntimeTests(unittest.TestCase):
    def test_resume(self):
        reports, wakes = [], []
        class Adapter:
            def run(self, execute, available):
                return {"reason":"no_eligible_work","outcomes":[]}
        serve(Adapter(), None, lambda: True, wakes.append,
              lambda: len(reports) == 3, reports.append)
        self.assertEqual(len(reports), 3)
        self.assertEqual(len(wakes), 2)

    def test_uncertain_transaction_stops(self):
        class Adapter:
            def run(self, execute, available):
                raise RuntimeError("checkpoint uncertain")
        with self.assertRaisesRegex(RuntimeError, "checkpoint uncertain"):
            serve(Adapter(), None, lambda: True, lambda _: None,
                  lambda: False, lambda _: None)
