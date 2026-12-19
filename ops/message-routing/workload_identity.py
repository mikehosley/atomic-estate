"""Verify GitHub's signed OIDC workload identity, never a supplied worker label."""
import hashlib
import json
import os
import urllib.parse
import urllib.request

REPOSITORY = "mikehosley/atomic-estate"
REPOSITORY_ID = "1498524401"
WORKFLOW = REPOSITORY + "/.github/workflows/authorized-execution.yml@refs/heads/main"
ISSUER = "https://token.actions.githubusercontent.com"
AUDIENCE = "atomic-estate-authorized-execution"
EVENTS = {"push", "schedule", "workflow_dispatch"}

def bind_claims(c, env):
    required = {"iss": ISSUER, "aud": AUDIENCE, "repository": REPOSITORY,
                "repository_id": REPOSITORY_ID, "ref": "refs/heads/main",
                "workflow_ref": WORKFLOW, "sub": "repo:" + REPOSITORY + ":ref:refs/heads/main"}
    if any(c.get(k) != v for k,v in required.items()):
        raise ValueError("untrusted workload identity")
    for key, variable in {"run_id":"GITHUB_RUN_ID","run_attempt":"GITHUB_RUN_ATTEMPT",
                          "sha":"GITHUB_SHA","event_name":"GITHUB_EVENT_NAME"}.items():
        if not c.get(key) or str(c[key]) != env.get(variable):
            raise ValueError("signed workload context mismatch: " + key)
    if c["event_name"] not in EVENTS or c.get("workflow_sha") != c["sha"]:
        raise ValueError("untrusted workflow event or revision")
    if not isinstance(c.get("jti"),str) or not c["jti"] or not str(c.get("actor_id","")).isdigit():
        raise ValueError("missing signed session identity")
    return {"provider":"github-actions","repository_id":REPOSITORY_ID,
            "workflow_ref":WORKFLOW,"workflow_sha":c["workflow_sha"],
            "run_id":str(c["run_id"]),"run_attempt":str(c["run_attempt"]),
            "actor_id":str(c["actor_id"]),
            "session_id":hashlib.sha256(c["jti"].encode()).hexdigest()}

def authenticate(env=None):
    import jwt
    env = os.environ if env is None else env
    if env.get("GITHUB_ACTIONS") != "true":
        raise ValueError("requires trusted GitHub Actions runtime")
    url = env["ACTIONS_ID_TOKEN_REQUEST_URL"]
    if urllib.parse.urlsplit(url).scheme != "https":
        raise ValueError("OIDC request must use HTTPS")
    separator = "&" if "?" in url else "?"
    req = urllib.request.Request(url + separator + urllib.parse.urlencode({"audience":AUDIENCE}),
                                 headers={"Authorization":"Bearer "+env["ACTIONS_ID_TOKEN_REQUEST_TOKEN"]})
    with urllib.request.urlopen(req, timeout=15) as response:
        token = json.load(response)["value"]
    key = jwt.PyJWKClient(ISSUER+"/.well-known/jwks", timeout=15).get_signing_key_from_jwt(token)
    claims = jwt.decode(token, key.key, algorithms=["RS256"], audience=AUDIENCE, issuer=ISSUER,
                        options={"require":["exp","iat","nbf","iss","aud","sub","jti"]})
    return bind_claims(claims,env)
