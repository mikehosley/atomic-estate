import unittest
from beta_batch import execute
class BatchTests(unittest.TestCase):
    def test_forward_progress(self):
        results=execute([{},dict(mode="synthetic",canonical_task_id="TEST",tool="studio.echo",payload=1)])
        self.assertEqual([r["status"] for r in results],["rejected","completed"])
    def test_bound(self):
        with self.assertRaises(ValueError): execute([{}]*51)
