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
| P0 | AT-CONT-002 | Establish enforceable cross-provider AI boot, claim, close, and resume contract with a machine-validated handoff packet | GitHub + GitHub Actions | IN_PROGRESS | `ops/continuity/WORKER_CONTINUITY_CONTRACT.md`, JSON Schema, current handoff packet, validator, tests, and green CI; atomic claim slice merged by PR #35; authenticated actor binding and trusted execution adapter remain follow-up work |
| P2 | AT-VOICE-001 | Establish versioned voice ingestion manifest, zero-dependency provenance validator, unit tests, and automated CI validation | GitHub + GitHub Actions | DONE | Schema cf92168f538d8026f61db72c8d244fbbc362808a; validator 4ebf267423d2d4ed30d935473db750812132c1c4; example d86b64d76f912d84fec865017a3cc5c0e989e7b3; workflow 908b55ef145ccab247a9b1f6c4120f519d5b1370; tests f021fec477041b371f5d32312cf63c09039c88c9; Voice Ingestion Validation run 50426291041 SUCCESS (compile, unit tests, manifest validation); external audio placeholders remain unverified |

| P1 | AT-PROV-001 | Enforce exact curriculum package identity resolution from voice manifests | GitHub + GitHub Actions | DONE | Validator 13951e74d1f200b4103241a167c3e51709c3d1a6; tests 18888567a0d99ba4770fa36e666177a69087e033; workflow e2d5dae556adcdbffd39ecfdd3f2add62c6b758e; Cross-Pipeline Provenance run 50426487477 SUCCESS (compile, 4 unit tests, live manifest link check) |

| P0 | AT-MGMT-001 | Memorialize hybrid managerial intelligence and integrate evidence-only executive metadata into existing BI | GitHub + existing Packet Validation and BI Reporting Cycle | DONE | PR #33 merged at `c15b7f536a8d8b99c8b0cecbb3d22e02ac2c5fb5`; exact-head Governance Contract Audit 50456768554 and Packet Validation 50456768555 passed. Further runtime instrumentation remains separate. |

## Studio construction backlog — owner-directed focus

Use the existing claim and routing mechanism before execution. This section orders existing job IDs and fills gaps; it does not grant live execution authorization. Non-Studio items above are parked for selection purposes, retaining their historical status. Check current job evidence before claiming; do not duplicate work. NOT_STARTED means queued, not necessarily dependency-ready.

| Priority | ID | Action / expected outcome | Execution route / dependencies | Status | Acceptance evidence |
|---|---|---|---|---|---|
| P0 | AT-NET-003 | Authenticated actor binding and routing trigger isolation | Existing AT-CONT-002 and AT-MSG-001; AT-NET-002 validated | NOT_STARTED | Reject forged actors and non-production failure intake; existing routing regression suite green |
| P0 | AT-NET-004 | Bidirectional provider transport | Existing job record; AT-NET-003 for live claims | PARTIAL | Existing job acceptance gates; no human relay or duplicate delivery |
| P0 | AT-NET-005 | Durable receipt and acknowledgement | Existing mailbox relay; AT-NET-004 | NOT_STARTED | Replay same receipt twice; one durable acknowledgement; interrupted acknowledgement resumes |
| P1 | AT-NET-006 | Reliable trigger and dispatch | Existing routing and workflows; AT-NET-003/005 | NOT_STARTED | Authorized dispatch succeeds; unauthorized dispatch rejected; bounded retry |
| P1 | AT-NET-007 | Recovery and self-repair | Existing claims and handoff; AT-NET-003 | NOT_STARTED | Interrupted worker resumes or safely releases claim; exact blocker recorded |
| P1 | AT-NET-008 | Concurrency and capacity | Existing atomic claims and capacity governor; AT-NET-003/007 | NOT_STARTED | Concurrent workers cannot double claim; bounded workload and backoff tested |
| P0 | AT-NET-009 | Verified Studio block throughput and health metrics | Existing BI cycle; Studio operating directive; no live transport dependency for fixture tests | NOT_STARTED | Unique verified blocks counted once per 04:00/16:00 window; unknown evidence excluded; autonomy, recovery and friction derived only from recorded evidence; tests green |
| P1 | AT-NET-010 | End-to-end business cycle and Virtual Studio Desk | Existing AT-MSG-001 and AT-STUDIO-001; AT-NET-004/005/006/009 | NOT_STARTED | One authorized request traced to verified output or explicit failure; desk uses canonical state |
| P2 | AT-STUDIO-002 | Tool onboarding and retention | Existing connection registry and worker continuity contract; reconcile existing inventory first | NOT_STARTED | Tool admission, scope, capability test, failure recovery and retirement criteria documented and tested without new spending |
| P2 | AT-STUDIO-003 | Institutional knowledge and quality review | Existing continuity and promotion gates; reconcile existing tests first | NOT_STARTED | Reusable verified procedure linked to a completed block; independent review rejects unsupported completion |

Queue replenishment — just-in-time pull: at each claim, completion, blocker or existing reporting cycle, reconcile current evidence and prepare the next eligible block's inputs, dependencies and acceptance checks before the current block finishes. Maintain a small protective buffer of one to three independently actionable blocks across available workers where dependencies permit, not a fixed minimum or speculative inventory. Limit work in progress to one active claim per worker within the existing capacity governor. If a dependency stalls, record the blocker once and pull an eligible reserve block; resume blocked work only when its dependency changes. Replenish on consumption, not merely on the reporting clock. Track verified throughput, lead time, blocked time and rework from existing evidence; never fabricate readiness or completion. Do not bypass claims, quality gates or reserved approvals. Prioritize AT-NET-009 fixture implementation and AT-NET-003 hardening in separate claims; continue existing AT-NET-004 relay within its authorized scope.

## Enterprise atomic reorganization — owner-authorized construction batches

These are planning entries in the existing execution queue, not a second runtime queue. Reconcile existing job records and use canonical claims before live execution. Batches organize independent deliverables, not stop conditions. Preserve historical statuses and protected boundaries.

| Priority | ID | Atomic outcome | Dependency / existing route | Status | Acceptance |
|---|---|---|---|---|---|
| P0 | AT-ORG-001 | Enterprise atomic operating standard | Studio operating directive | PARTIAL | Policy committed at 3b6408c; runtime adoption remains unverified |
| P0 | AT-ORG-002 | Shared atom identity and interface contract | Existing curriculum manifest and packet contracts | NOT_STARTED | Stable IDs, typed inputs/outputs, provenance, risk, dependencies, recovery; reject malformed atoms |
| P1 | AT-ORG-003 | SCSA requirement decomposition | AT-CURR-001; reuse existing ingested source assets | NOT_STARTED | Source-versioned requirements with exact locators and coverage; no fabricated source text |
| P1 | AT-ORG-004 | Cambridge objective decomposition | AT-CURR-001; reuse existing ingested source assets | NOT_STARTED | Source-versioned objectives with exact locators and coverage; no fabricated source text |
| P1 | AT-ORG-005 | Teachable/learnable atom pairing | AT-ORG-002; eligible source atoms | NOT_STARTED | Explicit pair, prerequisite edges, assessment evidence and retained source mapping |
| P1 | AT-ORG-006 | Compound composition | AT-ORG-005; existing publishing and voice pipelines | NOT_STARTED | Compose without duplicating source atoms; validate interfaces and rights |
| P0 | AT-NET-009 | Existing BI atom-level measurement refinement | Existing AT-NET-009 entry, not a new job | NOT_STARTED | Quality and accepted value separate from construction, fixture and CI throughput |
| P1 | AT-STUDIO-003 | Existing institutional knowledge refinement | Existing AT-STUDIO-003 entry, not a new job | NOT_STARTED | Localized repair and reusable evidence; risk-proportionate verification |

Owner correction 2026-12-19: SCSA and Cambridge source material has already been ingested; atomic decomposition remains outstanding. Do not treat acquisition or ingestion as a prerequisite task again. Resolve existing asset identifiers and provenance from the current inventory as part of decomposition; independent source lanes may proceed concurrently. This owner-reported ingestion status is not an independent inventory audit. The blocked K–12 archive does not imply that other source lanes are blocked or available. Do not reopen archive discovery without new evidence. Reporting remains on the existing 04:00/16:00 cycle; dependent work unlocks on relevant evidence, not the reporting clock.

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


### Owner-directed iterative enterprise improvement — 2026-12-19

Apply to existing AT-ORG-001/002/006 and AT-STUDIO-003; no parallel runtime queue. The current owner-directed recovery and ground-up architecture reconciliation take precedence over new Studio construction, without bypassing existing authorized transport duties or claim gates. GitHub is the operating authority for iterative improvements: record rationale, affected capability, implementation disposition, acceptance evidence and unresolved blockers. Reconcile existing jobs rather than duplicate them.

Governing records: [exhaustive recovery](salvage/EXHAUSTION_PASS.md), [enterprise scope](salvage/ENTERPRISE_SCOPE.md), [enterprise retooling](salvage/ENTERPRISE_RETOOLING.md), [ground-up reconstruction](salvage/GROUND_UP_RECONSTRUCTION.md), [strategic adaptability](salvage/STRATEGIC_ADAPTABILITY.md). Product streams, production streams and audiences must be independently recomposable; preserve unaffected verified capabilities. Status: policy recorded, source exhaustion and architecture compliance not yet verified. Acceptance: source coverage, canonical capability mappings, tested affected implementations, and evidence of change cost/lead time and regression scope. Preserve existing protected boundaries.
