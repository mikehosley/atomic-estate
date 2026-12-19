"""Order supply demand by deadline, priority and stable identity."""
from datetime import datetime
def order(demands):
    def key(d):
        t=datetime.fromisoformat(d["needed_by"].replace("Z","+00:00"))
        if t.tzinfo is None: raise ValueError("timezone required")
        return (t,d.get("priority","P9"),d["task_ref"])
    return sorted(demands,key=key)
