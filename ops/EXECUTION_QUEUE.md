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
- The operator, publishing operation, holding company, studio, Asia operations desk, and AI workers use one shared message board. Do not create separate boards.

## Executive closeout window

The Los Angeles holding company clock remains available for approximately three additional business hours after the New York publishing day closes on most business days. It closes open business from New York, reviews escalations, and handles executive decisions reserved to authorized humans. Capital outlay, budgets, major purchases, hiring, and commercial commitments must be presented with the amount, business reason, alternatives, impact, and required decision. AI workers may prepare analysis but cannot approve spending or make reserved human decisions. The Asia desk records the decision and routes the approved action.

## Active queue

| Priority | ID | Action / expected outcome | Execution route | Status | Acceptance evidence |
|---|---|---|---|---|---|
| P0 | AT-CONT-001 | Adopt five-record AI continuity boot/close contract | GitHub | DONE | Five canonical records committed; see commits acb01ea8, e05e4b23, a19c994b, c7316e7f, 8a6ed74c |
| P0 | AT-APPS-001 | Verify CI for latest Apps Script browser-capture changes | GitHub Actions | DONE | Commit 14d56257bb4949ee04d39cdcbf9b6ae9a029ff2f; run 50415225529 (Apps Script Governance #17), all 7 validation steps passed |
| P0 | AT-GLOBAL-001 | Establish the three-clock global publishing operating model and two American-facing daily report formats | GitHub + scheduled reports | DONE | Operating model commit 0f878927; board commit 3bdb9570; 4 AM report f041f28f; 4 PM report 6eae3de1; both scheduled report instructions updated successfully |
| P0 | AT-BOARD-OPS-001 | Establish concise shared-board signal rules, one-pass blocker discovery, anti-loop behavior, and publish the operating notice | GitHub board governance | DONE | DEC-AT-009; ops/message-routing/BOARD.md; ops/message-routing/ROUTING_CONTRACT.md; bulletin notice in ops/message-routing/notices/ |
| P0 | AT-CURR-PAYLOAD-001 | Locate, ingest, and verify the canonical K–12 curriculum archive; replace the zero-byte placeholder only after source identity, bytes, size, and SHA-256 are verified | Authorized GitHub repositories and connected storage; then curriculum validator + provenance CI | BLOCKED | No verified archive found in the checked GitHub repository trees or Library search; Google Drive connector is administrator-disabled. Single unblock action: provide/enable one authorized source location containing the archive. Do not re-request metadata separately if the archive itself is accessible. |
| P1 | AT-MSG-001 | Build the working shared message board and delivery process for the operator, American publishing, holding company, studio, Asia desk, and AI workers | GitHub-backed board view and message routing | IN_PROGRESS | Merged by PR #27 as commit 71bdc726aa109bb591d9813f409f95adbc5cd158. PR validation run 50428477689 passed 11 unit tests and base-branch queue/event checks. Post-merge push CI run 50428547176 SUCCESS: compilation, 13 unit tests, previous-commit queue/event transition validation, and generated-board check. Operator interface and live delivery adapter are not yet implemented. |
| P1 | AT-STUDIO-001 | Connect American publishing instructions to studio production requests and verified YouTube delivery packages | Shared board + production records | NOT_STARTED | Each production output traces to an authorized publishing request and includes actual files, quality checks, and delivery status |
| P1 | AT-APPS-002 | Design and implement container-bound Apps Script discovery/capture path | Research + Apps Script API + browser utility | BLOCKED_PENDING_VERIFICATION | Verified API scope and tested discovery/capture evidence; no completeness claim before then |
| P1 | AT-APPS-003 | Run operator-authorized standalone Apps Script source capture | Google Apps Script browser editor | WAITING_ON_OPERATOR_AUTHORIZATION | Export summary reports capture_complete=true and zero outstanding failures |
| P1 | AT-APPS-004 | Reconcile captured Script IDs, project manifest, source hashes, and duplicate candidates | GitHub + captured export | BLOCKED_ON_CAPTURE | Every discovered Script ID represented exactly once; source hashes and exceptions recorded |
| P2 | AT-APPS-005 | Audit triggers, deployments, libraries, scopes, bound containers, and runtime parity | Workspace + evidence records | NOT_STARTED | Per-project evidence; unknowns remain explicitly unknown |
| P1 | AT-CURR-001 | Establish versioned curriculum package manifest contract, standard-library provenance validator, external-asset baseline, and automated CI validation | GitHub + GitHub Actions | DONE | Files committed in 00554a786f8f423db2788d0f29b79d68085229bf, 401dcbc9153503376399367cbc3aa530eb5e1f3e, 6b8141d9fdda229bcef094208d6228bd3b7c7d14, and 043bed03073f744c3e3c091cc55efbc70b5b063b; Curriculum Validation run 50426068065 SUCCESS (compile and manifest validation passed) |
| P0 | AT-CONT-002 | Establish enforceable cross-provider AI boot, claim, close, and resume contract with a machine-validated handoff packet | GitHub + GitHub Actions | DONE | PR #31 merged at `1143e688ccc25afbf7ed4ad4a6e25dd171f646d0`; Governance Contract Audit run `50450682621` passed on exact PR head `c5952d44cd9f025b6e5b4ebbfc9d5591ae48a7cd`. Authenticated actor binding and task-claim concurrency are separate follow-ups. |
| P0 | AT-OPS-001 | Establish strict packet validation, opportunity funnel, capacity governor, evidence-only BI reporting, scheduled reporting workflow, and fail-closed execution promotion gate | GitHub + GitHub Actions | DONE | PR #30 squash-merged at `de62c0096502150bb99fbf46e604229f3bd02eae`; Packet Validation run `50451566631` passed on exact pre-merge head `991c29856b4bcbe6e6b10510890ec68f260f6669`; 10 files, 716 additions. Operational ledger and entity policy remain intentionally empty. |
| P0 | AT-CONT-003 | Bind worker actions to authenticated runtime actor identity; reject self-reported or mismatched actor labels | GitHub + GitHub Actions | IN_PROGRESS | Acceptance: identity comes from a verifiable runtime-authenticated source; actor/provider/session binding is explicit; spoofing, missing identity, mismatch, and unauthorized action tests fail closed; CI passes. |
| P1 | AT-CONT-004 | Implement machine-enforced task leases and atomic collision prevention | GitHub + GitHub Actions | QUEUED | Acceptance: concurrent claim attempts cannot both acquire the same task; lease expiry/recovery and ownership checks are tested; durable claim evidence is recorded. Depends on AT-CONT-003. |
| P1 | AT-SURFACE-API-001 | Define formal, versioned API contracts for Compendium surfaces and their canonical-core/proposal boundaries | GitHub + GitHub Actions | QUEUED | Acceptance: machine-readable schemas, compatibility/version policy, validators, fixtures, ownership, and CI; architecture remains PROPOSED until Owner approval. |
| P2 | AT-VOICE-001 | Establish versioned voice ingestion manifest, zero-dependency provenance validator, unit tests, and automated CI validation | GitHub + GitHub Actions | DONE | Schema cf92168f538d8026f61db72c8d244fbbc362808a; validator 4ebf267423d2d4ed30d935473db750812132c1c4; example d86b64d76f912d84fec865017a3cc5c0e989e7b3; workflow 908b55ef145ccab247a9b1f6c4120f519d5b1370; tests f021fec477041b371f5d32312cf63c09039c88c9; Voice Ingestion Validation run 50426291041 SUCCESS (compile, unit tests, manifest validation); external audio placeholders remain unverified |

| P1 | AT-PROV-001 | Enforce exact curriculum package identity resolution from voice manifests | GitHub + GitHub Actions | DONE | Validator 13951e74d1f200b4103241a167c3e51709c3d1a6; tests 18888567a0d99ba4770fa36e666177a69087e033; workflow e2d5dae556adcdbffd39ecfdd3f2add62c6b758e; Cross-Pipeline Provenance run 50426487477 SUCCESS (compile, 4 unit tests, live manifest link check) |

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
