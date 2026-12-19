"""Compose existing runtime components without introducing a second queue."""
from ops.studio.portable_worker import execute
from ops.studio.runtime_worker import executor
from ops.studio.runtime_service import expedite

def run(adapter, persist_evidence, gate, available, stopping, report):
    """Deployment supplies trusted canonical adapter and durable evidence sink."""
    worker = executor(adapter.authenticate, execute, persist_evidence)
    return expedite(adapter, worker, available, gate, stopping, report)
