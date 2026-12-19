import unittest
from forecast_switch import decide
class ForecastSwitchTests(unittest.TestCase):
    def test_independent_lane(self):
        def lane(i,**kw): return dict(id=i,status="READY",approval_required=False,capacity=1,ready_count=2,completion_per_hour=2,supply_lead_hours=2,ci_wait_hours=0)|kw
        r=decide([lane("a",unresolved_dependencies=["supply"]),lane("b")])
        self.assertEqual(r["selection"]["lane"],"b")
        self.assertIn("ACQUIRE_OR_RESOLVE",r["forecasts"][0]["actions"])
