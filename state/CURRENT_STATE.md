# Atomic Taxonomy — Current State

**Last updated:** 2026-12-19  
**Authority:** GitHub repository state and verified evidence  
**Operating model:** Stateless AI workers; durable project records; human approval for consequential actions.

## Mission

Atomic Taxonomy is the operating organization. Atomic Estate is its content, knowledge, and architecture repository. GitHub is the authoritative control plane for source, specifications, decisions, work queues, and audit evidence. Google Workspace remains an execution runtime where required.

## Active architecture and controls

- AI Continuity and Context Architecture is defined by the five durable records in `state/`, `governance/`, and `ops/`.
- AI workers must boot from current GitHub records, not reconstruct project state from long conversation histories.
- Work products and decisions must be written back to GitHub before a worker considers a session handed off.
- AI providers are replaceable workers. No provider, conversation, MCP connection, or personal account history is the authoritative project database.
- The 4:00 AM and 4:00 PM Asia/Phnom_Penh reports are user-facing checkpoints, not limits on when the user may initiate work or make decisions.
- Routine authorized work should proceed between checkpoints. Escalate urgent blockers and approval-required actions without waiting for a scheduled report.
- The operator and all AI workers use one shared message board. There are no separate human and AI boards. Board messages use ordinary language and have one shared identity and status, whether displayed as Markdown or represented as JSON.
- The board rules are recorded in `ops/message-routing/BOARD.md`; the routing rules are in `ops/message-routing/ROUTING_CONTRACT.md`.
- The board definition and message records are committed. A live board interface and automatic delivery service are not yet implemented.

## Protected systems and boundaries

### AssetOS

- Disposition: **PRESERVE_DO_NOT_RETIRE**.
- `retirement_eligible: false`.
- Preserve its independent operation, sheets, structure, records, and safety/dead-man's-vault behavior.
- No deletion, flattening, replacement, wrapper conversion, forced migration, or retirement.
- Only demonstrably generic utilities may be considered for extraction after dependency review; extraction does not change AssetOS disposition.

### Apps Script migration

- The control standard is `governance/apps-script/CONTROL_STANDARD.md`.
- The project register is `governance/apps-script/project-manifest.json`.
- Local `clasp` bulk capture exists but requires the operator's authenticated local environment.
- Browser capture utility exists at `scripts/apps-script/browser-capture/`. It discovers visible standalone Apps Script projects only; it does not discover container-bound projects attached to Sheets or Docs.
- Browser capture requires operator authorization and Apps Script API enablement. No live Workspace capture or complete inventory is claimed.
- Captured source, triggers, deployments, dependencies, and runtime parity are separate evidence states. Green CI is not proof of Workspace runtime parity.

## Verified repository evidence currently recorded

- Apps Script control standard and project manifest are present.
- Browser capture utility and fail-closed capture/failure-ledger behavior are present.
- CI was previously verified green for commit `3222d483014219514836930c06e87a3c26ad088b` (workflow run `50414959407`).
- Later browser-capture hardening commits are recorded in repository history: `f8dae707`, `a24bd426`, `03e7fdb`, and `14d56257`. CI was verified green on latest browser-capture change `14d56257bb4949ee04d39cdcbf9b6ae9a029ff2f`: Apps Script Governance run `50415225529` (#17), including compile, browser utility syntax check, parser tests, and manifest/preservation validation.
- The message board definition is committed at `ops/message-routing/BOARD.md`; the shared-board routing contract is committed at `ops/message-routing/ROUTING_CONTRACT.md`. This is a design baseline, not a live board or automatic delivery service.
- Workspace inventory, container-bound discovery, source export completion, and runtime parity remain **PENDING / NOT VERIFIED**.

## Known integration boundaries

- Google Drive connector is unavailable in the current ChatGPT environment (administrator-disabled).
- ChatGPT does not have access to the user's authenticated local `clasp` session or Google browser session.
- GitHub integration is available for repository reads and commits.
- Do not claim a disconnected service is connected or that an external action was performed without tool evidence.

## Current operating priorities

1. Build the shared message board so the operator and AI workers can read and post to the same messages.
2. Add the board view and routing validation; ensure readable messages and structured records always show the same content and status.
3. Close the standalone-versus-container-bound Apps Script discovery gap.
4. Obtain an operator-authorized source capture, then reconcile IDs, source hashes, and project manifest.
5. Preserve AssetOS independently throughout.

## Truthfulness rule

Use explicit states: **VERIFIED**, **PENDING**, **BLOCKED**, **SUPERSEDED**, or **UNKNOWN**. Never promote an intended action to completed status without evidence. When a newer record supersedes an older task, mark the old task SUPERSEDED and link the replacement; do not keep reporting it as open.
