"""Durable local operational evidence; canonical transaction ledger stays authoritative."""
import json
import os
import time
import uuid
from scale_capacity import feedback

class Telemetry:
    def __init__(self, path, run_id):
        if not run_id:
            raise ValueError("run identity required")
        self.path=path
        self.run_id=run_id
        self.previous=time.monotonic()

    def __call__(self,event):
        now=time.monotonic()
        record=dict(event,event_id=str(uuid.uuid4()),run_id=self.run_id,
                    seconds=round(now-self.previous,6))
        with open(self.path,"a",encoding="utf-8") as stream:
            stream.write(json.dumps(record,sort_keys=True)+"\n")
            stream.flush()
            os.fsync(stream.fileno())
        self.previous=now

def report(path):
    with open(path,encoding="utf-8") as stream:
        records=[json.loads(line) for line in stream if line.strip()]
    result=feedback(records)
    result["timing_basis"]="elapsed between observer events within run"
    return result
