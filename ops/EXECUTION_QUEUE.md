# Atomic Taxonomy — Execution Queue

**Last reconciled:** 2026-12-19  
**Queue owner:** Atomic Taxonomy operator  
**Ordering:** Highest priority first; statuses must reflect evidence, not intention.

## Operating rules

- Every item must have an identifier, outcome, execution route, dependencies, acceptance criteria, and status.
- Before starting, reconcile the item against current GitHub state and the Decision Register. A task that has been replaced is marked **SUPERSEDED**, not left open.
- Do not create duplicate tasks from old chat instructions.
- AI workers may execute authorized, reversible repository work. Ask for approval before irreversible actions, external spending, legal commitments, production releases, permission changes, or changes to protected systems.
- Record commits, CI run IDs, test results, and other evidence on completion.
- Queue updates are durable GitHub changes, not chat-only status.
- Messages for the operator and AI workers use one shared board defined in `ops/message-routing/BOARD.md`. Do not create separate boards.

## Active queue

| Priority | ID | Action / expected outcome | Execution route | Status | Acceptance evidence |
|---|---|---|---|---|---|
| P0 | AT-CONT-001 | Adopt five-record AI continuity boot/close contract | GitHub | DONE | Five canonical records committed; see commits acb01ea8, e05e4b23, a19c994b, c7316e7f, 8a6ed74c |
| P0 | AT-APPS-001 | Verify CI for latest Apps Script browser-capture changes | GitHub Actions | DONE | Commit 14d56257bb4949ee04d39cdcbf9b6ae9a029ff2f; run 50415225529 (Apps Script Governance #17), all 7 validation steps passed |
| P1 | AT-MSG-001 | Build one shared message board for the operator and all AI workers, with readable messages and matching structured records | GitHub-backed board view and message routing | READY | A person and an AI worker can read and post to the same board; messages have one ID and one status; changes are visible to both; no duplicate human/AI boards |
| P1 | AT-APPS-002 | Design and implement container-bound Apps Script discovery/capture path | Research + Apps Script API + browser utility | BLOCKED_PENDING_VERIFICATION | Verified API scope and tested discovery/capture evidence; no completeness claim before then |
| P1 | AT-APPS-003 | Run operator-authorized standalone Apps Script source capture | Google Apps Script browser editor | WAITING_ON_OPERATOR_AUTHORIZATION | Export summary reports capture_complete=true and zero outstanding failures |
| P1 | AT-APPS-004 | Reconcile captured Script IDs, project manifest, source hashes, and duplicate candidates | GitHub + captured export | BLOCKED_ON_CAPTURE | Every discovered Script ID represented exactly once; source hashes and exceptions recorded |
| P2 | AT-APPS-005 | Audit triggers, deployments, libraries, scopes, bound containers, and runtime parity | Workspace + evidence records | NOT_STARTED | Per-project evidence; unknowns remain explicitly unknown |
| P2 | AT-CONT-002 | Add machine-readable schemas/validation for continuity records and stale/superseded task detection | GitHub CI | NOT_STARTED | Tests reject malformed records, duplicate IDs, stale open superseded work, and missing handoff fields |

## Superseded / stale item handling

- **W1-VERIFY-001:** User reports this as superseded and a prior example of stale state persisting in another assistant's history. Treat it as **SUPERSEDED / NOT ACTIVE** for operational reporting. The exact replacement ID is not yet verified here; reconcile against repository evidence before recording a replacement link. Do not reopen it from conversation history alone.

## Completion protocol

When an item is completed:
1. Record exact commit SHA, workflow run, test evidence, or external evidence.
2. Mark the item DONE and include the evidence reference.
3. Update `state/CURRENT_STATE.md` if current reality changed.
4. Append to `governance/DECISION_REGISTER.md` only if a durable rule or decision changed.
5. Rewrite `ops/HANDOFF.md` with the next executable action.

When blocked, state the exact missing capability, permission, input, or decision. Do not disguise a human authorization requirement as technical completion.
