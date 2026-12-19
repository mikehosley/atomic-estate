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
- Workspace inventory, container-bound discovery, source export completion, and runtime parity remain **PENDING / NOT VERIFIED**.

## Known integration boundaries

- Google Drive connector is unavailable in the current ChatGPT environment (administrator-disabled).
- ChatGPT does not have access to the user's authenticated local `clasp` session or Google browser session.
- GitHub integration is available for repository reads and commits.
- Do not claim a disconnected service is connected or that an external action was performed without tool evidence.

## Current operating priorities

1. Make these five records the boot/close contract for every AI worker.
2. Verify current GitHub head and CI after the latest browser-capture changes.
3. Close the standalone-versus-container-bound Apps Script discovery gap.
4. Obtain an operator-authorized source capture, then reconcile IDs, source hashes, and project manifest.
5. Preserve AssetOS independently throughout.

## Truthfulness rule

Use explicit states: **VERIFIED**, **PENDING**, **BLOCKED**, **SUPERSEDED**, or **UNKNOWN**. Never promote an intended action to completed status without evidence. When a newer record supersedes an older task, mark the old task SUPERSEDED and link the replacement; do not keep reporting it as open.
