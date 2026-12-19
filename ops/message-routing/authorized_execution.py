"""Bounded automatic execution: reconcile false production CI exceptions.

Only a signed main-branch GitHub workload can invoke the live entry point.
No arbitrary commands, publishing, spending, external writes or AI impersonation.
"""
import datetime as dt
import json
import os
import pathlib
import re
import sys
import urllib.request
import claim_transaction as tx
import engine
import workload_identity as wi

def fetch_run(run_id):
    if not re.fullmatch(r"[0-9]+",run_id):
        raise ValueError("invalid source run id")
    req=urllib.request.Request("https://api.github.com/repos/"+wi.REPOSITORY+"/actions/runs/"+run_id,
        headers={"Authorization":"Bearer "+os.environ["GH_TOKEN"],"Accept":"application/vnd.github+json",
                 "X-GitHub-Api-Version":"2022-11-28"})
    with urllib.request.urlopen(req,timeout=15) as response:
        return json.load(response)

def classify(run, run_id):
    if (str(run.get("id"))!=run_id or str((run.get("repository") or {}).get("id"))!=wi.REPOSITORY_ID
            or run.get("status")!="completed" or run.get("conclusion")!="failure"):
        raise ValueError("source failure not independently verified")
    head=run.get("head_repository") or {}
    if not run.get("head_branch") or not run.get("event") or not re.fullmatch(r"[0-9a-f]{40}",str(run.get("head_sha",""))) or not head.get("id"):
        raise ValueError("source provenance incomplete")
    if run["head_branch"]=="main" and str(head["id"])==wi.REPOSITORY_ID and run["event"] in wi.EVENTS:
        return None # Actual production failure: never claim repair from classification alone.
    return {"handler":"reconcile_nonproduction_ci_failure","outcome":"NONPRODUCTION_EXCEPTION_RECONCILED",
            "source_run_id":run_id,"source_head_sha":run["head_sha"],"source_branch":run["head_branch"],
            "source_event":run["event"],"source_repository_id":str(head["id"]),
            "source_conclusion":"failure","repair_claimed":False}

def eligible(repo, message):
    mid=message["message_id"]
    if (message["status"]!="READY" or message["destination"]!="ai-worker" or
        message.get("action_class")!="ORDINARY" or message.get("approval_required") is not False or
        message.get("source")!="github_actions.workflow_run" or
        message.get("board_signal")!="READY" or
        message.get("task_ref")!={"repository":wi.REPOSITORY,"path":"ops/jobs/"+mid} or
        not re.fullmatch(r"ATOPS-[A-F0-9]{20}",mid)):
        return None
    job=engine.load_json(repo/"ops/jobs"/mid/"job.json")
    run_id=job.get("source_event",{}).get("run_id")
    if (job.get("trigger")!="CI_FAILED" or job.get("message_id")!=mid or not isinstance(run_id,str) or
        job.get("idempotency_key")!="ATOPS:CI_FAILED:"+run_id or
        message.get("idempotency_key")!=job["idempotency_key"]):
        raise ValueError("job identity mismatch")
    return run_id

def execute_once(repo, identity, get_run=fetch_run):
    repo=pathlib.Path(repo)
    base=tx.git(repo,"rev-parse","HEAD")
    if tx.remote_head(repo)!=base:
        return {"status":"STALE_CHECKOUT"}
    queue=engine.load_json(repo/"ops/message-routing/queue.json")
    for message in sorted(queue["messages"],key=lambda m:(m["priority"],m["created_at"],m["message_id"])):
        run_id=eligible(repo,message)
        if run_id is None:
            continue
        verification=classify(get_run(run_id),run_id)
        if verification is None:
            continue
        mid=message["message_id"]
        end=(dt.datetime.now(dt.timezone.utc)+dt.timedelta(minutes=10)).isoformat()
        try:
            claimed=tx.transact(repo,base,mid,"LEASED","ai-worker",identity=identity,lease_expires_at=end)
        except tx.ClaimConflict:
            return {"status":"CLAIM_CONFLICT_OR_UNCERTAIN","message_id":mid}
        # Recheck source evidence after the confirmed claim. No external side effects.
        confirmed=classify(get_run(run_id),run_id)
        if confirmed!=verification:
            raise ValueError("source evidence changed; leave lease for reconciliation")
        ref="https://github.com/"+wi.REPOSITORY+"/actions/runs/"+run_id
        done=tx.transact(repo,claimed["commit"],mid,"ACKNOWLEDGED","ai-worker",identity=identity,
                         claim_id=claimed["event"]["claim_id"],evidence_ref=ref,verification=confirmed)
        return {"status":"COMPLETED","message_id":mid,"claim_commit":claimed["commit"],
                "completion_commit":done["commit"],"evidence_ref":ref}
    return {"status":"NO_ELIGIBLE_HANDLER"}

def main():
    identity=wi.authenticate()
    repo=pathlib.Path(__file__).resolve().parents[2]
    if tx.git(repo,"rev-parse","HEAD")!=identity["workflow_sha"]:
        raise ValueError("checkout does not match signed workflow revision")
    print(json.dumps(execute_once(repo,identity),sort_keys=True))

if __name__=="__main__":
    main()
