"""Atomic queue/ledger/board commit and compare-and-swap publication.

Trusted callers only. This module does not authenticate a policy principal.
No work may begin until the remote claim commit is confirmed.
"""
import json
import pathlib
import subprocess
import engine

REF = "refs/heads/main"
PATHS = ("ops/message-routing/queue.json", "ops/message-routing/events.jsonl", "ops/message-routing/BOARD.md")

class ClaimConflict(RuntimeError):
    pass

def git(repo, *args):
    result = subprocess.run(["git", *args], cwd=repo, text=True, capture_output=True)
    if result.returncode:
        raise ClaimConflict("Git operation rejected or uncertain: " + args[0])
    return result.stdout.strip()

def remote_head(repo):
    result = git(repo, "ls-remote", "--exit-code", "origin", REF).split()
    if len(result) != 2 or result[1] != REF:
        raise ClaimConflict("cannot establish remote main")
    return result[0]

def prepare(repo, base, message_id, target, actor, *, identity=None, verification=None, **kwargs):
    """Create one local commit; it is NOT a successful claim."""
    repo = pathlib.Path(repo)
    if git(repo, "status", "--porcelain", "--untracked-files=no"):
        raise ClaimConflict("requires isolated clean checkout")
    if git(repo, "rev-parse", "HEAD") != base or remote_head(repo) != base:
        raise ClaimConflict("stale base; reload before attempting a new claim")
    qpath, epath, bpath = [repo / p for p in PATHS]
    q = engine.load_json(qpath)
    w = engine.load_json(qpath.with_name("workers.json"))
    ev = engine.read_events(epath)
    updated, event = engine.transition(q, w, message_id, target, actor, q["revision"], **kwargs)
    if identity is not None:
        event["authenticated_identity"] = identity
        if target != "LEASED":
            prior = next((e for e in reversed(ev) if e.get("message_id")==message_id and e.get("event_type")=="LEASED"), None)
            if not prior or prior.get("authenticated_identity") != identity:
                raise ValueError("authenticated claim session mismatch")
    if verification is not None:
        if target != "ACKNOWLEDGED" or identity is None:
            raise ValueError("verification requires authenticated completion")
        event["verification"] = verification
    errors = engine.validate(updated, w, ev + [event], q, ev)
    if errors:
        raise ValueError("; ".join(errors))
    qpath.write_text(json.dumps(updated, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    with epath.open("a", encoding="utf-8") as out:
        out.write(json.dumps(event, sort_keys=True) + "\n")
    bpath.write_text(engine.render(updated, ev + [event]), encoding="utf-8")
    git(repo, "add", "--", *PATHS)
    git(repo, "commit", "-m", "ops: atomic " + target + " " + message_id)
    return git(repo, "rev-parse", "HEAD"), event

def publish(repo, base, commit):
    """Exact old-ref CAS, restricted to a single direct child; never rewrite history."""
    if git(repo, "rev-list", "--parents", "-n", "1", commit).split() != [commit, base]:
        raise ClaimConflict("candidate must be exactly one child of expected base")
    changed = set(git(repo, "diff-tree", "--no-commit-id", "--name-only", "-r", commit).splitlines())
    if changed != set(PATHS):
        raise ClaimConflict("candidate must contain only queue, ledger and board")
    # Explicit expected old SHA, not an implicit tracking ref. The candidate
    # is a direct child, so the only permitted successful update is fast-forward.
    git(repo, "push", "--force-with-lease=" + REF + ":" + base, "origin", commit + ":" + REF)
    if remote_head(repo) != commit:
        raise ClaimConflict("remote advanced or outcome uncertain; reconcile before work")
    return commit

def transact(repo, base, message_id, target, actor, **kwargs):
    commit, event = prepare(repo, base, message_id, target, actor, **kwargs)
    publish(repo, base, commit)
    return {"commit": commit, "event": event, "status": "REMOTE_CONFIRMED"}
