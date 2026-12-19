import unittest
from ops.studio.voice_dependencies import affected_lessons

class VoiceDependencyTests(unittest.TestCase):
    def test_shared_reference(self):
        lessons = [{"lesson_id":"a","narration_keys":["shared","a"]},
                   {"lesson_id":"b","narration_keys":["shared","b"]},
                   {"lesson_id":"c","narration_keys":["c"]}]
        self.assertEqual(affected_lessons(lessons, ["shared"]), ["a","b"])
        self.assertEqual(affected_lessons(lessons, ["missing"]), [])
    def test_duplicate_rejected(self):
        lesson = {"lesson_id":"a","narration_keys":[]}
        with self.assertRaises(ValueError):
            affected_lessons([lesson,lesson], [])
