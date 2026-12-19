# Atomic Taxonomy — Durable Message Routing Contract

**Status:** V1 design baseline  
**Authority:** GitHub repository state  
**Generated board view:** `ops/message-routing/BOARD.md`  
**Human operating rules:** `ops/message-routing/BOARD_RULES.md`  
**Queue:** `ops/message-routing/queue.json`

## 1. Purpose

Provide one shared place for the operator and every AI worker to send, receive, and follow messages that move work forward. There is no separate human board and AI board. Conversations are temporary; board messages, queue state, and evidence are durable.

## 2. One board, two representations

- `BOARD.md` is generated from queue and event state; `BOARD_RULES.md` defines how the shared board is read and used.
- Each message is one record. It may be stored in Markdown for people or JSON for software, but both formats represent the same message and must share the same message identifier and status.
- The readable board must show the same messages and current statuses that the routing system uses. It must not become a second, competing record.
- Every message uses ordinary language. Do not use unexplained technical terms, abbreviations, shorthand, slogans, or decorative descriptions.
- Every message says who sent it, who must act, what action is required, its status, and what happens next.
- The board includes instructions, questions, approvals, acknowledgements, blockers, failures, and completed results.
- Task instructions and project decisions remain in their authoritative project files. A message points to them; it does not create another copy of the blueprint.

## 3. Canonical records

- `queue.json`: current message state and delivery eligibility.
- `queue.schema.json`: validates the queue envelope.
- `message.schema.json`: validates each queued message.
- `event.schema.json`: validates immutable routing events.
- `events.jsonl`: append-only delivery, acknowledgement, retry, and failure history. Create this ledger when the first event is emitted.
- `BOARD.md`: deterministic plain-language view generated from queue and events.
- `BOARD_RULES.md`: human operating rules for the one shared board.
- Task instructions and outputs remain in their authoritative repository files. A message references them with `task_ref`.

## 4. Message lifecycle

`READY → LEASED → ACKNOWLEDGED`

Recoverable failure:

`LEASED → RETRY_WAIT → READY`

Terminal paths:

`LEASED → FAILED` when policy or error is terminal; `RETRY_WAIT → DEAD_LETTER` when attempts are exhausted; any nonterminal state may become `CANCELLED` only through an authorized cancellation event.

A lease has an expiry. If a worker disappears, a lease-expiry event returns the message to retry evaluation. A worker must not treat a lease as permission to perform an action requiring separate approval.

## 5. Delivery and acknowledgement rules

1. A dispatcher selects only `READY` messages whose `not_before` time has arrived and whose approval requirements are satisfied.
2. Before delivery, it records a `LEASED` event and sets a bounded lease.
3. The worker confirms acceptance promptly, then reports completion with an evidence reference. A rejection is recorded explicitly.
4. Completion requires a durable result reference: commit SHA, CI run, artifact path, or other verifiable evidence.
5. A message is not complete because it was delivered, opened, or discussed.
6. Updates change the existing message's status. Do not create competing copies of the same request.

## 6. Idempotency and duplicate protection

- `message_id` is immutable and globally unique.
- `idempotency_key` identifies the intended operation. Re-delivery with the same key must not repeat a non-idempotent side effect.
- Before executing, a worker checks whether the idempotency key already has a completed event.
- GitHub commit writes must use current file/blob state and avoid concurrent overwrite. External side effects require their own idempotency mechanism or explicit human review.

## 7. Retry policy

- Increment `attempt_count` for each actual delivery attempt, not for polling.
- Retry only temporary failures and expired leases.
- Use bounded exponential backoff with jitter; honor provider retry-after instructions. Cap attempts at `max_attempts`.
- Do not retry authorization failures, invalid instructions, schema violations, safety blocks, or approval denials without a changed input or explicit operator direction.
- When attempts are exhausted, set `DEAD_LETTER`, record the final error, and preserve all prior events.

## 8. Failure and escalation

Every failure event records message ID, attempt, actor, timestamp, error code, concise explanation, and evidence/reference where available. Never place credentials, tokens, personal secrets, or full sensitive payloads in an event.

Escalate immediately when the message involves a safety issue, data loss risk, protected-system boundary, production outage, approval-required action, or a blocker that prevents other work. Routine failures remain visible and are included in the next 4 AM / 4 PM report.

## 9. Approval boundary

The board and queue cannot grant authority. External spending, legal commitments, permission changes, production releases, irreversible actions, and modifications to protected systems require the operator's explicit approval. Approval must be recorded before the action is sent for execution.

AssetOS remains `PRESERVE_DO_NOT_RETIRE`; this routing layer does not authorize migration, modification, or retirement.

## 10. GitHub is durable control state, not a real-time broker

The queue and event ledger are versioned in GitHub. A separate board interface and delivery service will be needed for live shared use and automatic delivery. They must use least-privilege credentials, bounded polling, concurrency control, duplicate protection, and auditable writes. Do not claim live display or automatic delivery until implemented and tested.

Routine authorized work continues between the 4 AM and 4 PM reporting checkpoints. Those times are not working-hour limits.

## 11. Required validation before production use

- Validate the queue and every event against the versioned schemas.
- Reject duplicate message IDs and duplicate active idempotency keys.
- Reject illegal state changes and attempts beyond the configured maximum.
- Detect expired leases and overdue messages.
- Verify every task reference resolves to the intended repository path and, when pinned, commit.
- Confirm no secret values are present.
- Test duplicate delivery, worker crash, lease expiry, temporary failure, terminal failure, retry exhaustion, cancellation, and approval gating.
- Confirm the human-readable board and structured records show the same messages and statuses.

V1 is a durable contract and data model. It is not yet a live board interface or automatic delivery service.


## 12. Signal quality, blocker discovery, and anti-loop controls

The shared board is an action/decision interface, not a transcript archive. Apply the following controls to every human and AI worker:

- One active message represents one action or decision. Never create a second message to repeat an existing request; update the original message.
- Each active message has one accountable owner, one verb-led action, one status, one next step with its owner, and one evidence reference or exact blocker.
- Detailed instructions, analysis, raw logs, and history live in linked task records. The board carries a concise summary and the link.
- Post only when ownership, action, status, next step, approval, blocker, or evidence materially changes. Acknowledgements and progress that do not change one of these fields do not create new board posts.
- The active view prioritizes decisions/approvals, blockers, actions due next, then verified completions. Completed messages leave the active view but remain in durable history.
- On a missing input or dependency, the assigned worker performs one bounded discovery pass across authorized sources and repositories. Record sources checked, access limitations, search time, and findings.
- If the asset or dependency is found, verify identity and provenance and continue. If not found, mark BLOCKED and identify the exact missing item, the single access/acquisition action, and its owner.
- Do not repeat a request for information already asked, retry an authorization failure, or re-run an unsuccessful search unless a material condition changes. Polling does not count as an execution attempt.
- After issuing one clear blocker notice, stop. Resume only when the missing input, permission, or decision changes. No circular handoffs or repeated "waiting at input gate" updates.
- A blocker record must not imply that discovery was attempted if it was not. Search evidence must identify repositories, branches/releases or connected services actually checked. State unavailable integrations explicitly.
- At each handoff, the outgoing worker leaves one executable next action, not a list of speculative possibilities.


## 13. Atomic task claims (AT-CONT-002)

The authoritative claim transaction is one Git commit containing the queue, append-only event ledger and generated board. An isolated clean checkout prepares exactly one direct child of the pinned main SHA; publication uses an explicit expected old ref and verifies the resulting remote head. A rejected or uncertain publication grants no execution right. Never retry by force or replay stale state; reload and reconcile. No external side effects before a confirmed claim.

Claims carry a unique public fencing identifier (not a credential), assigned worker, bounded expiry (maximum one hour), and attempt count. Completion/retry/failure must present the current identifier and unexpired owner lease. Overlapping task paths cannot be leased simultaneously. Expired leases are not silently reassigned; operator reconciliation records expiry, retry time and evidence, then a fresh claim receives a different identifier. A stale worker cannot complete a new claim. External side effects still need downstream idempotency/fencing.

The previous local dispatcher acknowledgement path is disabled. The transaction module is a trusted-caller primitive, not an authentication service. The registry's worker labels do not prove identity; unattended live claims remain disabled until an authenticated actor adapter is implemented and tested. No changes to AssetOS or approval boundaries. CI exercises two independent clones racing for one remote ref, and checks the winning queue, event and board together. This is not a claim of live GitHub contention or production delivery.

## 14. Autonomous communication guardrails (AT-MGMT-001)
Routine internal notices do not require individual owner approval. Use the existing queue, event IDs and worker registry. The communication policy and guard are a read-only eligibility layer, not a second queue or authority grant. A notice requires an explicitly routed, enabled Gemini principal, a pinned canonical public-safe job reference, ordinary action, current eligible state, and a new event ID. Generic AI worker labels do not imply Gemini identity. Only fixed metadata is emitted. Resolve the owner mailbox alias privately; never store addresses, credentials or raw private messages in Git. Verify current main, reference existence, route authorization, recipient, quota and Sent history immediately before dispatch; reconcile uncertain sends, do not retry blindly. Mailbox delivery is not provider acknowledgement or completion. Existing authenticated claims, reserved approvals, capacity, rights and release gates remain binding. No incremental expenditure or protected enterprise changes. Human reporting checkpoints do not throttle routine work. Current routes are empty; authenticated provider binding and actual dispatch adapter remain unverified. No transport side effects in CI.
