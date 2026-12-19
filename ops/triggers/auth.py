"""Authenticated GitHub actor to policy-principal binding for AT-OPS-002."""
def resolve_identity(workers, authenticated_actor, event_sender, principal_id, role_id, scope):
    if not authenticated_actor or not event_sender or authenticated_actor != event_sender:
        raise ValueError("unverified sender: authenticated actor and event sender must match")
    matches = [x for x in workers.get("authenticated_identities", [])
               if x.get("github_login") == authenticated_actor and x.get("enabled") is True]
    if len(matches) != 1:
        raise ValueError("unrecognized or ambiguous authenticated GitHub actor")
    identity = matches[0]
    if identity.get("principal_id") != principal_id:
        raise ValueError("authenticated actor does not match claimed principal_id")
    if role_id not in identity.get("role_ids", []):
        raise ValueError("authenticated actor is not permitted for claimed role_id")
    if scope not in identity.get("scopes", []):
        raise ValueError("authenticated actor lacks required authorized scope: " + scope)
    principals = {x.get("worker_id"): x for x in workers.get("workers", [])}
    principal = principals.get(principal_id)
    if not principal or not principal.get("enabled"):
        raise ValueError("claimed principal is not enabled in worker registry")
    return {"authenticated_actor": authenticated_actor, "principal_id": principal_id,
            "role_id": role_id, "authorized_scope": scope}
def authorize_trigger(workers, authenticated_actor, event_sender, trigger, principal_id, role_id):
    return resolve_identity(workers, authenticated_actor, event_sender, principal_id, role_id,
                            "trigger:" + trigger)
def authorize_ack(workers, authenticated_actor, event_sender, principal_id, role_id, status):
    return resolve_identity(workers, authenticated_actor, event_sender, principal_id, role_id,
                            "ack:" + status)
