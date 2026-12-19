# Atomic Taxonomy — Worker Handoff

**Last handoff update:** 2026-12-19  
**Current phase:** Establishing durable AI continuity records and Apps Script migration controls.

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
- A prior green CI run is recorded for commit `3222d483014219514836930c06e87a3c26ad088b`, run `50414959407`. Later hardening commits exist; the latest CI status must be checked before claiming the current head is green.

## Supersession check

- `W1-VERIFY-001` is reported by the operator as superseded. Do not report it as open. Its exact replacement identifier is not yet verified in the repository; confirm the replacement from current source evidence before adding a link. Conversation history alone is insufficient to establish the replacement.

## Next action to resume

**AT-APPS-001 — Verify CI for the latest Apps Script browser-capture changes.**

Execution:
1. Read the latest repository commit on the default branch.
2. Query workflow runs for the latest relevant Apps Script capture commit(s).
3. Inspect job results, not just run metadata.
4. Update `state/CURRENT_STATE.md` and `ops/EXECUTION_QUEUE.md` with exact commit SHA, run ID, and pass/fail result.
5. Then proceed to AT-APPS-002: verify a safe discovery route for container-bound projects.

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
