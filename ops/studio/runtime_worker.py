"""Execute canonical assignments using the existing portable worker."""
def executor(authenticate, run_command, persist_evidence):
    def execute(assignment, lease):
        actor = authenticate()
        if (not actor or actor == "operator"
                or lease.get("worker_id") != actor
                or lease.get("status") != "REMOTE_CONFIRMED"
                or lease.get("message_id") != assignment["message_id"]
                or not lease.get("claim_id")):
            raise RuntimeError("authenticated confirmed lease required")
        commands = {"studio-tests":"studio.tests",
                    "studio-smoke":"studio.smoke",
                    "acquisition-tests":"acquisition.tests"}
        command = commands[assignment["command_id"]]
        result = run_command(command)
        evidence = persist_evidence(assignment, lease, result)
        if not isinstance(evidence, str) or not evidence.strip():
            raise RuntimeError("durable execution evidence required")
        return {"status":"COMPLETED" if result.get("exit_code") == 0 else "FAILED",
                "evidence_ref":evidence}
    return execute
