"""Host management boundary; backend must provide real service observations."""
class RuntimeManager:
    def __init__(self, backend, service_id):
        if not isinstance(service_id, str) or not service_id.strip():
            raise ValueError("service identity required")
        self.backend = backend
        self.service_id = service_id

    def inspect(self):
        state = self.backend.inspect(self.service_id)
        if state.get("service_id") != self.service_id:
            raise RuntimeError("service identity mismatch")
        return state

    def start(self):
        state = self.inspect()
        if state.get("status") == "running":
            return state
        if state.get("status") != "stopped":
            raise RuntimeError("reconcile service before starting")
        self.backend.start(self.service_id)
        return self.inspect()

    def stop(self):
        state = self.inspect()
        if state.get("status") == "stopped":
            return state
        self.backend.stop(self.service_id)
        return self.inspect()

    def recover(self, reconcile):
        state = self.inspect()
        if state.get("status") != "stopped":
            raise RuntimeError("confirm stopped before recovery")
        if reconcile() is not True:
            raise RuntimeError("canonical reconciliation required")
        return self.start()
