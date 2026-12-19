import unittest
from candidate_review import review
class ReviewTests(unittest.TestCase):
    def test_missing(self):
        self.assertEqual(review({"repository":"x/y","status":"candidate"},{})["status"],"review_required")
    def test_never_install(self):
        r=review({"repository":"x/y","status":"candidate"},dict(commit="x",license_text="x",dependency_review="x",notices="x"))
        self.assertFalse(r["installation_authorized"])
