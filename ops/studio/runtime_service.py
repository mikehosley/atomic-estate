"""Portable supervisor. Deployment supplies authenticated adapter and wake source."""
def serve(adapter, execute, available, wait_for_change, stopping, report):
    """Compatibility supervisor for existing wake callbacks."""
    while not stopping():
        result = adapter.run(execute, lambda: not stopping() and available())
        report(result)
        if stopping():
            return
        if result["reason"] not in {"no_eligible_work", "capacity_exhausted"}:
            raise RuntimeError("unrecognized drain result")
        wait_for_change(result["reason"])

def expedite(adapter, execute, available, gate, stopping, report):
    """Capture wake generation before draining to avoid lost notifications.
    Deployment must notify on durable queue, retry and capacity changes,
    and close the gate on shutdown. Transaction uncertainty propagates.
    """
    while not stopping():
        generation = gate.snapshot()
        result = adapter.run(execute, lambda: not stopping() and available())
        report(result)
        if stopping():
            return
        if result["reason"] not in {"no_eligible_work", "capacity_exhausted"}:
            raise RuntimeError("unrecognized drain result")
        if not gate.wait(generation):
            return
