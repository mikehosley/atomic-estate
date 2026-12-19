"""Portable supervisor. Deployment supplies authenticated adapter and wake source."""
def serve(adapter, execute, available, wait_for_change, stopping, report):
    """Wait on queue/capacity changes; never treat a completed batch as shutdown.
    wait_for_change must block until a durable change or shutdown notification.
    Uncertain canonical transactions propagate for reconciliation.
    """
    while not stopping():
        result = adapter.run(execute, lambda: not stopping() and available())
        report(result)
        if stopping():
            return
        if result["reason"] not in {"no_eligible_work", "capacity_exhausted"}:
            raise RuntimeError("unrecognized drain result")
        wait_for_change(result["reason"])
