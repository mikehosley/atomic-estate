"""Read-only Gemini API authentication probe; no inference or Workspace access."""
import json
import os
import urllib.error
import urllib.request

URL = 'https://generativelanguage.googleapis.com/v1beta/models?pageSize=1'


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def probe(key, opener=None):
    if not key or not key.strip():
        return 'CREDENTIAL_MISSING'
    if opener is None:
        opener = urllib.request.build_opener(NoRedirect()).open
    try:
        request = urllib.request.Request(URL, headers={'x-goog-api-key': key}, method='GET')
        with opener(request, timeout=15) as response:
            if response.status != 200:
                return 'UNEXPECTED_RESPONSE'
            payload = json.loads(response.read(65537))
            if not isinstance(payload, dict) or not isinstance(payload.get('models'), list):
                return 'UNEXPECTED_RESPONSE'
            return 'API_AUTHENTICATED'
    except urllib.error.HTTPError as exc:
        return {400: 'REQUEST_REJECTED', 401: 'AUTH_REJECTED', 403: 'ACCESS_DENIED',
                429: 'RATE_LIMITED'}.get(exc.code, 'HTTP_FAILURE')
    except (urllib.error.URLError, TimeoutError, OSError):
        return 'TRANSPORT_FAILURE'
    except (ValueError, TypeError):
        return 'UNEXPECTED_RESPONSE'


if __name__ == '__main__':
    status = probe(os.environ.get('GEMINI_API_KEY'))
    print(json.dumps({'probe': 'gemini_model_catalog', 'status': status,
                      'inference_performed': False, 'workspace_access_verified': False}))
    raise SystemExit(0 if status == 'API_AUTHENTICATED' else 1)
