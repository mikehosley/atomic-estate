# Atomic Taxonomy — Worker Handoff

**Last handoff update:** 2026-12-19  
**Current phase:** Build one shared message board for the operator and all AI workers.

## Boot contract

Every AI worker must read these records before acting:
1. `state/CURRENT_STATE.md`
2. `ops/EXECUTION_QUEUE.md`
3. `ops/HANDOFF.md`
4. `governance/DECISION_REGISTER.md`
5. `ops/CONNECTION_REGISTRY.md`

Then:
- Verify the current repository head and inspect relevant files/workflows.
- Reconcile all proposed work against active queue items and decisions.
- Check whether referenced tasks are DONE, SUPERSEDED, BLOCKED, or still active.
- Do not treat conversation history as current project truth.
- Do not repeat a previously attempted inaccessible route when the Connection Registry records it as unavailable.

## Current verified position

- The five continuity records have been created as the canonical boot/close layer.
- Apps Script governance standard, project manifest, local bulk-capture tooling, and browser-based standalone capture utility exist in the repository.
- Browser capture has explicit failure tracking and does not report completion while outstanding failures remain.
- Browser capture scope is standalone Apps Script projects visible to the authorized account. Container-bound Apps Script projects attached to Sheets or Docs remain outside its discovery scope.
- No live Workspace capture, complete Workspace script inventory, trigger/deployment audit, or runtime parity is claimed.
- AssetOS remains **PRESERVE_DO_NOT_RETIRE** and is excluded from forced migration or retirement.
- CI is verified green on latest browser-capture change `14d56257bb4949ee04d39cdcbf9b6ae9a029ff2f`: Apps Script Governance run `50415225529` (#17). All seven substantive workflow steps passed.
- One shared message board is now the required design for the operator and all AI workers. Its plain-language rules are in `ops/message-routing/BOARD.md`; its structured message and routing records are in `ops/message-routing/`.
- The board definition is committed, but the live board display and automatic message delivery are not built or tested. Do not claim messages are automatically routed.

## Supersession check

- `W1-VERIFY-001` is reported by the operator as superseded. Do not report it as open. Its exact replacement identifier is not yet verified in the repository; confirm the replacement from current source evidence before adding a link. Conversation history alone is insufficient to establish the replacement.

## Next action to resume

**AT-MSG-001 — Build the shared message board.**

Execution:
1. Choose the simplest GitHub-backed interface that lets the operator and every authorized AI worker read and post to the same board.
2. Make each message appear in ordinary language, with sender, recipient, requested action, status, next step, and evidence.
3. Keep one message identity and one status across the readable board and structured records. Do not create separate human and AI versions.
4. Add validation so the board view and stored message records cannot disagree.
5. Test posting, accepting, updating, completing, requesting approval, and reporting a blocker.
6. Only then implement automatic delivery. Do not describe a board display as a delivery service.

## Close contract

Before ending a work session:
- Commit all completed repository changes.
- Update current state when facts or status changed.
- Update queue statuses and evidence.
- Append a decision only when a durable rule changes.
- Update the connection registry only when integration availability, authorization, scope, or boundary changes.
- Rewrite this handoff with the exact stop point and one next action.
- State what remains unknown or blocked.
- Never claim a task is complete without verifiable evidence.

## Approval boundary

Obtain explicit operator approval before irreversible changes, external spending, legal commitments, production releases, permission changes, or modifications that could compromise protected systems. Routine repository documentation, tests, and reversible implementation within approved scope may proceed.
