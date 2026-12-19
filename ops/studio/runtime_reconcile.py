"""Bridge verified durable revisions to the in-process expediter."""
class RevisionObserver:
    def __init__(self, gate):
        self.gate = gate
        self.revision = None

    def observe(self, revision):
        if not isinstance(revision, str) or not revision.strip():
            raise ValueError("verified revision required")
        if revision == self.revision:
            return False
        self.gate.notify()
        self.revision = revision
        return True
