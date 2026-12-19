import unittest
from beta_evidence import summarize
class EvidenceTests(unittest.TestCase):
    def test_no_promotion(self):
        r=summarize([{"status":"completed"},{"status":"failed"}])
        self.assertFalse(r["operational_completion"])
        self.assertEqual(r["counts"],{"completed":1,"failed":1})
