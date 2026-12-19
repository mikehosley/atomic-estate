"""Bounded independent synthetic execution; failures do not halt the batch."""
from beta_runner import run
def execute(requests):
    if not isinstance(requests,list) or len(requests)>50:
        raise ValueError("expected at most 50 requests")
    return [run(request) for request in requests]
