# Cross-Provider AI Worker Continuity Contract

**Contract ID:** AT-CONT-002  
**Version:** 1.0.0  
**Authority:** GitHub `main` records and owner-approved decisions  
**Applies to:** ChatGPT, Gemini, Claude, Grok, Muse, future AI workers, and human operators

## 1. Operating principle

AI providers are replaceable workers. They do not own project memory, task authority, credentials, or business decisions. GitHub is the shared durable record. A chat transcript, model memory, provider workspace, or connector session is never the source of truth.

This contract governs work across providers. It does not assume that providers share credentials, tools, memory, browser sessions, or GitHub permissions. Each provider must independently verify its own access and must not claim another provider performed or verified an action.

## 2. Authority hierarchy

Resolve conflicts in this order:

1. Explicit, current owner instruction for the specific action.
2. Active owner-approved decisions in `governance/DECISION_REGISTER.md`.
3. Current protected-system boundaries and connection limits in `state/CURRENT_STATE.md` and `ops/CONNECTION_REGISTRY.md`.
4. Active work in `ops/EXECUTION_QUEUE.md`.
5. Current handoff packet and `ops/HANDOFF.md`.
6. Conversation history, provider memory, generated summaries, and assumptions.

A lower-ranked source cannot silently override a higher-ranked source. If two authoritative records conflict, stop the affected action, preserve both records, and raise one precise owner decision request. Do not guess.

## 3. Mandatory boot sequence

Before taking action, every worker must:

1. Identify the repository and exact branch. Confirm the current HEAD SHA.
2. Read `state/CURRENT_STATE.md`, `governance/DECISION_REGISTER.md`, `ops/EXECUTION_QUEUE.md`, `ops/CONNECTION_REGISTRY.md`, and `ops/HANDOFF.md`.
3. Read this contract and the current structured handoff packet at `ops/continuity/handoff.current.json`.
4. Verify that the packet's `source_commit` is an ancestor of the branch being used and that the packet is not superseded by a newer packet or commit.
5. Reconcile the proposed task ID against the active queue, decision register, and latest evidence. Confirm it is not DONE, SUPERSEDED, BLOCKED, or already actively claimed by another worker.
6. Verify the exact tool, repository, branch, and permissions available to this provider. Never infer Gemini access from ChatGPT access or vice versa.
7. Record a worker claim before substantive work. Claims are coordination signals, not security credentials or proof of identity.

If any required source is unavailable or inconsistent, do not proceed on assumptions. Record one blocker with the missing source and the single next action.

## 4. Task claim and collision control

- Each task has one accountable human owner and, while work is active, one named worker claim.
- A claim records provider, worker/session label, task ID, branch, starting HEAD SHA, start time, and intended output.
- A worker must check for a newer claim or task update immediately before writing.
- Two providers must not independently edit the same branch or file set at the same time.
- Use a separate branch per implementation task. Never force-push. Never write directly to `main` unless a separate explicit owner instruction authorizes it.
- If the branch head changes unexpectedly, stop and reconcile; do not overwrite the other worker's changes.
- Claims expire when their stated expiry passes. Expiry does not authorize destructive cleanup or imply work was completed.

## 5. Durable execution rules

- Every material action must be tied to a queue task ID and a Git commit, issue, pull request, or verifiable external evidence.
- Keep source artifacts, decisions, task state, and evidence in GitHub. Do not leave the only copy of a decision or deliverable in a provider chat.
- Use append-only decision history. Correct stale task status explicitly; never silently erase the old decision or evidence.
- Preserve exact identifiers, branch names, commit SHAs, workflow run IDs, and file paths.
- Do not mark a task DONE because code was drafted, a PR was opened, or CI passed. Completion requires the queue's acceptance evidence.
- Do not repeat a failed search or inaccessible route unless a material condition changes. Check the connection registry first.
- Do not infer zero activity, cost, revenue, or exceptions from missing telemetry.
- Never copy credentials, tokens, private keys, or secret values into GitHub handoffs.

## 6. Human authority and protected systems

AI workers may perform authorized, reversible repository work. They may prepare decisions but may not approve spending, legal commitments, ownership changes, production releases, permission changes, or other reserved human actions.

AssetOS remains independent and protected by DEC-AT-004. This contract does not authorize its migration, modification, replacement, or retirement. No provider may use Atomic Estate as a route to bypass that boundary.

## 7. Mandatory close and handoff

Before ending or switching providers, the current worker must:

1. Stop starting new work.
2. Commit completed work to its task branch and verify the resulting commit SHA.
3. Update the queue with exact status and evidence.
4. Update current state only when the authoritative project reality changed.
5. Append a decision only when a durable rule changed.
6. Update the connection registry only when a capability or permission boundary changed.
7. Update `ops/continuity/handoff.current.json` with the exact stop point, completed work, remaining work, blockers, branch, HEAD SHA, and one next action.
8. Update `ops/HANDOFF.md` to point to the structured packet and summarize the next action.
9. Verify that all updates are committed and readable from GitHub before declaring handoff complete.

A handoff is not complete while essential state exists only in chat.

## 8. Resume protocol

The receiving worker must independently repeat the boot sequence. It must verify the source commit and branch head, read the actual files, and inspect the latest task evidence. It must not trust a pasted summary as proof. It should continue from the recorded stop point, not restart completed work.

If a previous provider's claim conflicts with GitHub, GitHub wins. If GitHub records conflict, stop and ask for the specific human decision.

## 9. Status vocabulary

Use only these operational states where applicable:

- `VERIFIED`: supported by current, inspectable evidence.
- `IN_PROGRESS`: work has a current owner/worker claim and an active execution path.
- `BLOCKED`: a specific external input, permission, or decision is missing.
- `PENDING`: not yet verified or not yet started.
- `DONE`: acceptance criteria met and evidence recorded.
- `SUPERSEDED`: replaced by a named newer task or decision.
- `UNKNOWN`: available evidence cannot establish the fact.

Never convert UNKNOWN or PENDING into DONE by inference.

## 10. Failure recovery

If a provider loses context, disconnects, or cannot access a required integration:

1. Do not reconstruct from memory or repeat the entire project discovery.
2. Re-read the current handoff packet and five canonical records.
3. Verify current GitHub HEAD and the last committed task evidence.
4. Resume only the one next action recorded in the handoff.
5. If the handoff is stale or incomplete, repair it from repository evidence and record the discrepancy.
6. If access is unavailable, record the provider-specific limitation; do not claim another provider has the same limitation.

This contract makes continuity portable. It does not create continuous background execution, grant cross-provider access, or replace owner authorization.
