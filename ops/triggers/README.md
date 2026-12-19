# AT-OPS-001 — Event-to-execution runtime

Milestone 1 connects real repository events to the authoritative AT-MSG-001 queue.

## Live adapters
- `repository_dispatch`: MESSAGE_RECEIVED, FILE_RECEIVED, ATOM_REQUESTED, VOICE_REQUESTED, AUDIT_PASSED, PRODUCTION_COMPLETED. A caller with repository write authority sends the matching event type and a `client_payload` containing the registry's idempotency field.
- `workflow_run`: failed named validation workflows become CI_FAILED queue tasks.
- `schedule`: expired leases become TASK_OVERDUE queue tasks.
- `workflow_dispatch`: validates the runtime; it does not invent an intake event.

## Execution path
The dispatcher validates the trigger and idempotency key, creates a READY queue message, appends an ENQUEUED event, and creates `ops/jobs/<message_id>/` with `job.json`, `outputs/`, and `evidence/`. It calls the existing AT-MSG-001 validator before persisting. The generated message board is refreshed from the queue and ledger.

## Acknowledgement
`python ops/triggers/dispatcher.py ack <MESSAGE_ID> LEASED --actor ai-worker`

`python ops/triggers/dispatcher.py ack <MESSAGE_ID> ACKNOWLEDGED --actor ai-worker --evidence ops/jobs/<MESSAGE_ID>/evidence/verification.json`

AT-MSG-001 enforces legal transitions and durable evidence. The actor is a policy principal, not cryptographic identity; GitHub repository write permissions protect the authoritative commit. This CLI is not a public endpoint.

## Boundaries
AssetOS is excluded. PR #28 is not a dependency. A VOICE_REQUESTED event creates a controlled job shell; it does not render audio. No Slack, Calendar, Drive, or external production delivery is claimed. Role labels are work-policy metadata, not independently authenticated agents.
