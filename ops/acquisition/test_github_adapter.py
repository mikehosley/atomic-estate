import io
import json
import unittest
from unittest.mock import patch
from github_adapter import discover

class AcquisitionTests(unittest.TestCase):
    @patch("github_adapter.urllib.request.urlopen")
    def test_discovery(self, open_url):
        items = [{"full_name":"example/tool","html_url":"https://github.com/example/tool","license":{"spdx_id":"MIT"},"stargazers_count":10},
                 {"full_name":"example/unknown","html_url":"https://github.com/example/unknown","license":None,"stargazers_count":0}]
        open_url.return_value = io.BytesIO(json.dumps({"items":items}).encode())
        result = discover("plugin framework", 100)
        self.assertEqual(result[0]["status"],"candidate")
        self.assertEqual(result[1]["status"],"manual_review")
        self.assertEqual(result[0]["provenance_status"],"unverified")
        self.assertIn("per_page=10",open_url.call_args.args[0].full_url)
        self.assertEqual(open_url.call_args.kwargs["timeout"],15)

if __name__ == "__main__":
    unittest.main()
