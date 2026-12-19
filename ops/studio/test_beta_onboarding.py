import unittest
from beta_onboarding import onboarding
class OnboardingTests(unittest.TestCase):
    def test_discovery(self):
        rows=onboarding()
        self.assertEqual(len({r["silo"] for r in rows}),len(rows))
        self.assertTrue(any("studio.discover" in r["available_beta_tools"] for r in rows))
