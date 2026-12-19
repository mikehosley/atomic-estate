"""Generate onboarding instructions from current registry, not a parallel registry."""
from gateway import discover
def onboarding():
    return [{"silo":s["silo"],"status":s["status"],"available_beta_tools":[t["name"] for t in s["tools"]]} for s in discover()]
