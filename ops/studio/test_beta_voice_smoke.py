import unittest
from voice_smoke import smoke
class VoiceSmokeTests(unittest.TestCase):
    def test_pipeline(self):
        self.assertTrue(smoke()["roundtrip"])
        self.assertEqual(smoke()["assembly"]["frames"],1920)
