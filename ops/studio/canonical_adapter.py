"""Bridge continuous pull to the canonical transaction contract.

The caller must supply a trusted authenticated principal resolver and an
isolated checkout refreshed to the canonical remote head before each read.
This module does not establish identity or authorize production activation.
"""
import datetime as dt
from continuous_pull import drain


class CanonicalAdapter:
    def __init__(self, snapshot, transact, authenticate, bindings, now, telemetry=None):
        self.snapshot = snapshot
        self.transact = transact
        self.authenticate = authenticate
        self.bindings = dict(bindings)
        self.now = now
        self.telemetry = telemetry

    def load(self):
        actor = self.authenticate()
        if not actor or actor == "operator":
            raise RuntimeError("authenticated non-operator worker required")
        base, queue = self.snapshot()
        eligible = dict(queue, messages=[
            m for m in queue["messages"]
            if m.get("destination") == actor
            and m.get("business_function") == "STUDIO"
            and m.get("board_signal") not in {"BLOCKED", "NEEDS_APPROVAL"}
            and m.get("attempt_count", 0) < m.get("max_attempts", 0)
        ])
        if any(m.get("destination") == actor and m.get("status") == "LEASED"
               for m in queue["messages"]):
            raise RuntimeError("existing worker lease requires reconciliation")
        self.base, self.actor = base, actor
        return eligible, self.bindings

    def claim(self, assignment):
        if self.authenticate() != self.actor:
            raise RuntimeError("principal changed")
        mid = assignment["message_id"]
        stamp = self.now()
        expiry = (dt.datetime.fromisoformat(stamp.replace("Z", "+00:00"))
                  + dt.timedelta(minutes=15)).isoformat().replace("+00:00", "Z")
        result = self.transact(self.base, mid, "LEASED", self.actor,
                               occurred_at=stamp, lease_expires_at=expiry)
        if result.get("status") != "REMOTE_CONFIRMED":
            raise RuntimeError("claim publication uncertain")
        base, queue = self.snapshot()
        message = next(m for m in queue["messages"] if m["message_id"] == mid)
        lease = message.get("lease", {})
        if (message["status"] != "LEASED" or lease.get("worker_id") != self.actor
                or not lease.get("claim_id")):
            raise RuntimeError("canonical lease not confirmed")
        return dict(lease, status="REMOTE_CONFIRMED", message_id=mid)

    def finish(self, assignment, lease, outcome):
        if self.authenticate() != self.actor:
            raise RuntimeError("principal changed")
        evidence = outcome.get("evidence_ref")
        if not evidence:
            return False
        base, _ = self.snapshot()
        target = "ACKNOWLEDGED" if outcome.get("status") == "COMPLETED" else "RETRY_WAIT"
        stamp = self.now()
        kwargs = dict(occurred_at=stamp, claim_id=lease["claim_id"], evidence_ref=evidence)
        if target == "RETRY_WAIT":
            kwargs["lease_expires_at"] = (dt.datetime.fromisoformat(stamp.replace("Z", "+00:00"))
                + dt.timedelta(minutes=1)).isoformat().replace("+00:00", "Z")
        result = self.transact(base, assignment["message_id"], target, self.actor, **kwargs)
        return result.get("status") == "REMOTE_CONFIRMED"

    def run(self, execute, available):
        return drain(self.load, self.claim, execute, self.finish, available, self.now,
                     observe=self.telemetry)
