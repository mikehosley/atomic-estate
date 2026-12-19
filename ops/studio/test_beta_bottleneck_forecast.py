import unittest
from bottleneck_forecast import forecast
class ForecastTests(unittest.TestCase):
    def test_early_warning(self):
        r=forecast(dict(id="a",ready_count=10,completion_per_hour=5,supply_lead_hours=3,ci_wait_hours=1))
        self.assertEqual(r["hours_to_starvation"],2)
        self.assertIn("REPLENISH_AND_PREPARE_SWITCH",r["actions"])
    def test_unknown_rate(self):
        r=forecast(dict(id="a",ready_count=0,completion_per_hour=0,supply_lead_hours=1,ci_wait_hours=0))
        self.assertIsNone(r["hours_to_starvation"])
        self.assertIn("SWITCH",r["actions"])
    def test_invalid(self):
        with self.assertRaises(ValueError): forecast(dict(id="a",ready_count=-1,completion_per_hour=1,supply_lead_hours=1,ci_wait_hours=0))
