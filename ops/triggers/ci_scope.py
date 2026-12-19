"""Only trusted main-branch CI failures belong in the production queue."""
import json
import sys
from pathlib import Path

REPOSITORY_ID = 1498524401
ALLOWED_EVENTS = {"push", "schedule", "workflow_dispatch"}
def is_production_failure(run):
    return (run.get("head_branch") == "main"
            and run.get("head_repository", {}).get("id") == REPOSITORY_ID
            and run.get("event") in ALLOWED_EVENTS
            and run.get("conclusion") == "failure")

def payload(event):
    run = event["workflow_run"]
    if event["repository"]["id"] != REPOSITORY_ID or not is_production_failure(run):
        raise ValueError("not a production CI failure")
    return {"run_id": str(run["id"]), "subject": "CI failure: " + run["name"],
            "summary": "Workflow run failed: " + run["html_url"], "event_id": str(run["id"])}

if __name__ == "__main__":
    Path(sys.argv[2]).write_text(json.dumps(payload(json.loads(Path(sys.argv[1]).read_text()))))
