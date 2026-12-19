import io
import unittest
import urllib.error
from gemini_api_probe import probe, URL


class Response(io.BytesIO):
    status = 200


class GeminiProbeTests(unittest.TestCase):
    def test_missing_key_no_network(self):
        self.assertEqual(probe('', lambda *a, **k: self.fail('network called')), 'CREDENTIAL_MISSING')

    def test_authenticated_catalog(self):
        def open_request(req, timeout):
            self.assertEqual(req.full_url, URL)
            self.assertEqual(req.get_method(), 'GET')
            self.assertEqual(req.get_header('X-goog-api-key'), 'test-only')
            self.assertNotIn('test-only', req.full_url)
            self.assertEqual(timeout, 15)
            return Response(b'{"models": []}')
        self.assertEqual(probe('test-only', open_request), 'API_AUTHENTICATED')

    def test_http_errors(self):
        for code, status in [(401, 'AUTH_REJECTED'), (403, 'ACCESS_DENIED'), (429, 'RATE_LIMITED'), (302, 'HTTP_FAILURE')]:
            def fail(*args, **kwargs):
                raise urllib.error.HTTPError(URL, code, 'test', {}, None)
            self.assertEqual(probe('test-only', fail), status)

    def test_malformed_response(self):
        self.assertEqual(probe('test-only', lambda *a, **k: Response(b'{"error": "test"}')), 'UNEXPECTED_RESPONSE')

    def test_transport_error(self):
        def fail(*a, **k):
            raise urllib.error.URLError('test')
        self.assertEqual(probe('test-only', fail), 'TRANSPORT_FAILURE')
