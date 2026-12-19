"""Continuous Studio pull loop; trusted adapters own canonical transactions.

No live adapter is installed here. A claim must be remotely confirmed before
execution; finish must durably record the outcome before another pull.
"""
from native_plan import plan
from scale_capacity import recovery_decision


def drain(load, claim, execute, finish, available, now, observe=None):
    """Pull until capacity or eligible demand ends, never at a batch boundary.

    load returns (queue, bindings); claim returns a confirmed lease or None
    for contention. finish persists evidence using that lease and returns True
    only on durable confirmation. Exceptions stop safely for reconciliation.
    """
    def signal(status, mid):
        decision = recovery_decision(status)
        if observe is not None:
            observe({"status":status,"message_id":mid,"occurred_at":now(),**decision})
        return decision
    attempted = set()
    outcomes = []
    while available():
        queue, bindings = load()
        ready = [p for p in plan(queue, bindings, now())
                 if p["message_id"] not in attempted]
        if not ready:
            return {"reason": "no_eligible_work", "outcomes": outcomes}
        assignment = ready[0]
        mid = assignment["message_id"]
        attempted.add(mid)
        lease = claim(assignment)
        if lease is None:
            signal("CLAIM_CONFLICT", mid)
            continue
        if lease.get("status") != "REMOTE_CONFIRMED" or lease.get("message_id") != mid:
            raise RuntimeError("claim not confirmed for assignment")
        try:
            outcome = execute(assignment, lease)
        except Exception as exc:
            outcome = {"status": "INTERRUPTED", "reason": type(exc).__name__}
            signal("INTERRUPTED", mid)
        if finish(assignment, lease, outcome) is not True:
            signal("CHECKPOINT_UNCERTAIN", mid)
            raise RuntimeError("checkpoint uncertain; reconcile before continuing")
        signal("CHECKPOINT_CONFIRMED", mid)
        outcomes.append({"message_id": mid, "outcome": outcome})
    return {"reason": "capacity_exhausted", "outcomes": outcomes}
