import unittest
from voice_analysis import measure
from test_beta_voice_packet import fixture
class AnalysisTests(unittest.TestCase):
    def test_measure(self):
        r=measure(fixture())
        self.assertEqual(r["frames"],3968)
        self.assertGreater(r["rms"],0)
