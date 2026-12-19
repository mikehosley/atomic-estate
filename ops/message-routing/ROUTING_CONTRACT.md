# Atomic Taxonomy — Durable Message Routing Contract

**Status:** V1 design baseline  
**Authority:** GitHub repository state  
**Queue:** `ops/message-routing/queue.json`

## 1. Purpose

Provide provider-independent delivery of executable work between the operator, AI workers, and automation. Conversations are temporary; queue state and evidence are durable.

## 2. Canonical records

- `queue.json`: current message state and delivery eligibility.
- `queue.schema.json`: validates the queue envelope.
- `message.schema.json`: validates each queued message.
- `event.schema.json`: validates immutable routing events.
- `events.jsonl`: append-only delivery, acknowledgement, retry, and failure history. Create this ledger when the first event is emitted.
- Task instructions and outputs remain in their authoritative repository files. A message references them with `task_ref`; it does not copy the blueprint into a second payload.

## 3. Message lifecycle

`READY → LEASED → ACKNOWLEDGED`

Recoverable failure:

`LEASED → RETRY_WAIT → READY`

Terminal paths:

`LEASED → FAILED` when policy or error is terminal; `RETRY_WAIT → DEAD_LETTER` when attempts are exhausted; any nonterminal state may become `CANCELLED` only through an authorized cancellation event.

A lease has an expiry. If a worker disappears, a lease-expiry event returns the message to retry evaluation. A worker must not treat a lease as permission to perform an action requiring separate approval.

## 4. Delivery and acknowledgement rules

1. A dispatcher selects only `READY` messages whose `not_before` time has arrived and whose approval requirements are satisfied.
2. Before delivery, it records a `LEASED` event and sets a bounded lease.
3. The worker returns an `ACCEPTED` acknowledgement promptly, then a `COMPLETED` acknowledgement with an evidence reference when done. A rejection is recorded explicitly.
4. Completion acknowledgement requires a durable result reference: commit SHA, CI run, artifact path, or other verifiable evidence.
5. A message is not complete because it was delivered, opened, or discussed.

## 5. Idempotency and duplicate protection

- `message_id` is immutable and globally unique.
- `idempotency_key` identifies the intended operation. Re-delivery with the same key must not repeat a non-idempotent side effect.
- Before executing, a worker checks whether the idempotency key already has a completed event.
- GitHub commit writes must use current file/blob state and avoid concurrent overwrite. External side effects require their own idempotency mechanism or explicit human review.

## 6. Retry policy

- Increment `attempt_count` for each actual delivery attempt, not for polling.
- Retry only transient failures (timeouts, temporary service unavailability, rate limits) and expired leases.
- Use bounded exponential backoff with jitter; honor provider retry-after instructions. Cap attempts at `max_attempts`.
- Do not retry authorization failures, invalid instructions, schema violations, safety blocks, or approval denials without a changed input or explicit operator direction.
- When attempts are exhausted, set `DEAD_LETTER`, record the final error, and preserve all prior events.

## 7. Failure and escalation

Every failure event records message ID, attempt, actor, timestamp, error code, concise error summary, and evidence/reference where available. Never place credentials, tokens, personal secrets, or full sensitive payloads in an event.

Escalate immediately when the message involves a safety issue, data loss risk, protected-system boundary, production outage, approval-required action, or a blocker that prevents other work. Routine failures remain visible in the ledger and are included in the next 4 AM / 4 PM report.

## 8. Approval boundary

The queue cannot grant authority. External spending, legal commitments, permission changes, production releases, irreversible actions, and modifications to protected systems require the operator's explicit approval. Approval must be recorded as a reference before dispatch.

AssetOS remains `PRESERVE_DO_NOT_RETIRE`; this routing layer does not authorize migration, modification, or retirement.

## 9. GitHub is durable control state, not a real-time broker

The queue and event ledger are versioned in GitHub. A separate dispatcher/poller will be needed for automatic delivery. It must use least-privilege credentials, bounded polling, concurrency control, idempotency checks, and auditable writes. Do not claim autonomous delivery until that runtime is implemented and tested.

## 10. Required validation before production use

- Validate queue and every event against the versioned schemas.
- Reject duplicate message IDs and duplicate active idempotency keys.
- Reject illegal state transitions and attempts beyond the configured maximum.
- Detect expired leases and overdue READY/RETRY_WAIT items.
- Verify every task reference resolves to the intended repository path and, when pinned, commit.
- Confirm no secret values are present.
- Test duplicate delivery, worker crash, lease expiry, transient failure, terminal failure, retry exhaustion, explicit cancellation, and approval gating.

V1 is a durable contract and data model. It is not yet a live dispatcher or production message broker.
