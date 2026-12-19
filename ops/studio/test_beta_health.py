import unittest
from beta_health import health
class HealthTests(unittest.TestCase):
    def test_registry(self):
        r=health()
        self.assertEqual(r["missing"],[])
        self.assertFalse(r["live_authenticated"])
