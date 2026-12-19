import unittest
from ops.studio.lesson_production_demand import forecast

class DemandTests(unittest.TestCase):
    def test_thousand_lessons(self):
        lessons = [{"lesson_id": str(i)} for i in range(1000)]
        result = forecast(lessons, ["0", "1"])
        self.assertEqual(result["outstanding_primary_videos"], 998)
        self.assertIsNone(result["relative_cost_target"])
        self.assertFalse(result["release_authorized"])

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            forecast([{"lesson_id":"a"}, {"lesson_id":"a"}])

    def test_unknown_completion(self):
        with self.assertRaises(ValueError):
            forecast([{"lesson_id":"a"}], ["b"])
