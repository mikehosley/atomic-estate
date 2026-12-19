"""Summarize actual synthetic outcomes without promoting operational tasks."""
from collections import Counter
def summarize(results):
    counts=Counter(r["status"] for r in results)
    return {"mode":"synthetic","operational_completion":False,"total":len(results),"counts":dict(counts)}
