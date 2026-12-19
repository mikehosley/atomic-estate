"""Recorder evaluation bracket; no provider activation or upload."""
import hashlib
from typing import Protocol
from voice_analysis import measure

class Recorder(Protocol):
    name: str
    version: str
    def start(self) -> None: ...
    def stop(self) -> bytes: ...

def evaluate(wav, recorder, session_id):
    if not session_id or not recorder.name or not recorder.version:
        raise ValueError("capture provenance required")
    metrics=measure(wav)
    if not metrics["frames"]:
        raise ValueError("empty recording")
    return {"session_id":session_id,"recorder":recorder.name,
            "version":recorder.version,"sha256":hashlib.sha256(wav).hexdigest(),
            "metrics":metrics,"owner_listening_review":"pending",
            "studio_grade_accepted":False}

class Capture:
    def __init__(self, recorder, session_id):
        if not session_id: raise ValueError("session required")
        self.recorder=recorder
        self.session_id=session_id
        self.state="idle"
    def start(self):
        if self.state!="idle": raise RuntimeError("capture not idle")
        self.state="starting"
        try:
            self.recorder.start()
        except Exception:
            self.state="failed"
            raise
        self.state="recording"
    def stop(self):
        if self.state!="recording": raise RuntimeError("not recording")
        self.state="stopping"
        try:
            wav=self.recorder.stop()
            evidence=evaluate(wav,self.recorder,self.session_id)
        except Exception:
            self.state="failed"
            raise
        self.state="captured"
        return wav,evidence
