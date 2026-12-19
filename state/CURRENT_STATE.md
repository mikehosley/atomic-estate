# Atomic Taxonomy — Current State

**Last updated:** 2026-12-19  
**Authority:** GitHub repository state and verified evidence  
**Operating model:** One global publishing operation, three business clocks, one shared board, stateless AI workers, and human approval for consequential actions.

## Mission

Atomic Taxonomy is the operating organization. Atomic Estate is its content, knowledge, and architecture repository. GitHub is the authoritative control plane for source, specifications, decisions, work queues, and audit evidence. Google Workspace remains an execution runtime where required.

## Global publishing operation

The authoritative operating model is `governance/GLOBAL_PUBLISHING_OPERATING_MODEL.md`.

Atomic Taxonomy operates through three business clocks:

1. **American publishing clock — Eastern Time, New York and Detroit.** Owns editorial direction, publishing priorities, studio instructions, YouTube release priorities, and acceptance of publishing deliverables.
2. **Holding company clock — Pacific Time, Los Angeles.** Owns holding company oversight, advisory board matters, subsidiary reporting, business performance, and strategic decisions.
3. **Asia operative and clearinghouse desk — Asia operations time.** Receives and routes instructions, coordinates execution, tracks work, checks outputs, manages handoffs, and prepares reports for the American functions.

The Los Angeles holding company clock is also an extended executive decision window. On most business days it remains active for approximately three additional business hours after the New York publishing day closes. It closes open business from New York and handles escalated executive decisions reserved to authorized humans, including capital outlay and budget approvals. AI workers may prepare analysis but cannot approve spending or make decisions reserved to humans. The Asia desk prepares decision requests, records the human decision, and routes approved actions.

The Asia desk is the central coordination and clearinghouse operation. It does not take editorial, commercial, legal, ownership, or holding-company decisions away from their authorized owners.

### Daily reporting

- **4:00 AM Asia operations desk report:** American evening wrap for New York and Detroit. It reports instructions received, work completed, studio and YouTube outputs, deliveries, remaining work, blockers, decisions needed, and the next authorized priorities.
- **4:00 PM Asia operations desk report:** American morning orientation for New York and Detroit. It leads with verified production outputs ready for review, scheduling, or release, with file links and quality-check status.

The two report formats are:
- `ops/reports/4AM_AMERICAN_EVENING_WRAP.md`
- `ops/reports/4PM_AMERICAN_MORNING_ORIENTATION.md`

Both scheduled reports have been updated successfully:
- Morning report automation: `6b25ca55a92c8191874f88aff4d7ef8c`
- Afternoon report automation: `6b25ca4f26648191bbede59f06669dee`

The schedules remain at 4:00 AM and 4:00 PM Asia operations local time. The report instructions require UTC, Eastern, Pacific, and Asia operations display times with daylight-saving-aware conversion. These checkpoints do not limit work at other hours.

### Studio direction

Studio production acts on instructions from the American publishing operation. The Asia desk records the request, coordinates production, checks the actual files and required quality evidence, and reports delivery. A production output marked ready for review is not automatically approved for publication.

## Shared message board

- The operator, publishing operation, holding company, studio, Asia operations desk, and AI workers use one shared board.
- No separate human, AI, department, or regional boards.
- Messages use ordinary language and one message identity and status across Markdown and JSON representations.
- The message schema now requires business function, decision owner, plain-language subject, action, and next step.
- Generated board view: `ops/message-routing/BOARD.md`.
- Human board rules: `ops/message-routing/BOARD_RULES.md`.
- Routing rules: `ops/message-routing/ROUTING_CONTRACT.md`.
- AT-MSG-001 foundation is merged into main as commit 71bdc726aa109bb591d9813f409f95adbc5cd158. PR validation run 50428477689 passed 11 unit tests and base-branch queue/event checks. Post-merge push CI run 50428547176 SUCCESS: compilation, 13 unit tests, previous-commit queue/event transition validation, and generated-board check. No automatic external delivery is claimed.

## Shared board signal-quality rule

- The common bulletin board is an action and decision interface, not a transcript archive.
- Every active message has one owner, one action, one status, one next step, and one evidence reference or exact blocker.
- Missing inputs trigger one bounded authorized discovery pass, followed by either verified execution or one precise blocker and its single owner/action. No repeated requests or unchanged failed searches.
- Humans and AI workers follow the same rules; detailed content stays in linked records.
- Durable rule: DEC-AT-009. Operating instructions: ops/message-routing/BOARD.md and ops/message-routing/ROUTING_CONTRACT.md.

## AI continuity and work controls

- Cross-provider contract: `ops/continuity/WORKER_CONTINUITY_CONTRACT.md` (AT-CONT-002).
- Structured, machine-validated handoff: `ops/continuity/handoff.current.json`; schema and validator live beside it.
- Each AI provider must independently verify its GitHub connection and permissions. No provider inherits another provider's access, memory, or claims.
- Work must use a separate task branch; verify the starting and resulting commit SHAs; close with a committed handoff packet. No direct-main writes by default.
- AT-CONT-002 v1.0.0 is merged into `main` by PR #31, merge commit `1143e688ccc25afbf7ed4ad4a6e25dd171f646d0`. Governance Contract Audit run `50450682621` passed on PR head `c5952d44cd9f025b6e5b4ebbfc9d5591ae48a7cd`. Remaining follow-up: authenticated worker identity and trusted execution adapter are not yet implemented. Atomic/concurrent task-claim controls were subsequently merged and tested in PR #35; see the atomic claims implementation slice below.

- AI workers must boot from current GitHub records, not reconstruct project state from long conversation histories.
- Work products and decisions must be written back to GitHub before a worker considers a session handed off.
- AI providers are replaceable workers. No provider, conversation, MCP connection, or personal account history is the authoritative project database.
- Routine authorized work should proceed between report checkpoints. Escalate urgent blockers and approval-required actions without waiting for a scheduled report.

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

- Global operating model committed: `0f878927`.
- Shared board updated for the three clocks: `3bdb9570`.
- 4:00 AM report template committed: `f041f28f`.
- 4:00 PM report template committed: `6eae3de1`.
- Message schema updated for business function, decision owner, subject, action, and next step: `aeb7c257`.
- Decision DEC-AT-008 records the three-clock model and reporting ownership: `64886785`.
- Both scheduled report instructions were updated successfully. The next scheduled runs remain 4:00 AM and 4:00 PM.
- Apps Script browser-capture CI was verified green on commit `14d56257bb4949ee04d39cdcbf9b6ae9a029ff2f`, workflow run `50415225529`.
- Workspace inventory, container-bound discovery, source export completion, and runtime parity remain **PENDING / NOT VERIFIED**.

## Known integration boundaries

- Google Drive connector is unavailable in the current ChatGPT environment (administrator-disabled).
- ChatGPT does not have access to the user's authenticated local `clasp` session or Google browser session.
- GitHub integration is available for repository reads and commits.
- Do not claim a disconnected service is connected or that an external action was performed without tool evidence.

## Current operating priorities

1. **AT-CURR-PAYLOAD-001 — BLOCKED:** ingest and verify the canonical K–12 curriculum archive. One bounded search across the checked GitHub repositories and Library did not surface the payload; Google Drive is administrator-disabled. The current manifest is still a zero-byte placeholder and has not been changed. Single unblock action: make the archive available through one authorized source location. Do not re-request separate metadata if the archive itself is accessible.
2. **AT-MSG-001 — IN_PROGRESS:** validate and harden the first GitHub-controlled message-routing implementation slice; then add authenticated operator controls and a separately authorized delivery adapter.
3. Connect American publishing instructions to studio production requests and verified YouTube delivery packages.
4. Close the standalone-versus-container-bound Apps Script discovery gap.
5. Obtain an operator-authorized source capture, then reconcile IDs, source hashes, and project manifest.
6. Preserve AssetOS independently throughout.

## Truthfulness rule

Use explicit states: **VERIFIED**, **PENDING**, **BLOCKED**, **SUPERSEDED**, or **UNKNOWN**. Never promote an intended action to completed status without evidence. When a newer record supersedes an older task, mark the old task SUPERSEDED and link the replacement; do not keep reporting it as open.

## Management architecture build — AT-MGMT-001

PR #30 is merged at `de62c0096502150bb99fbf46e604229f3bd02eae`: packet validation, capacity governor, evidence-only BI, scheduled reporting and operations front door. AT-MGMT-001 extends that baseline through `governance/MANAGERIAL_INTELLIGENCE_OPERATING_STANDARD.md`, machine-readable policy, executive metadata projection and tests. This slice is reporting and policy validation only; authenticated identity, atomic claims, competitive deliberation routing and beneficiary measurement remain unverified follow-ups. No new financial or publication authorization; AssetOS remains independent.

**AT-MGMT-001 initial slice: VERIFIED MERGED.** PR #33 merged at `c15b7f536a8d8b99c8b0cecbb3d22e02ac2c5fb5`; exact-head Governance Contract Audit 50456768554 and Packet Validation 50456768555 passed. Post-merge push CI passed: Governance Contract Audit 50456848044 and Packet Validation 50456848015. Next engineering task: authenticated actor binding and atomic claims. Full competitive deliberation and beneficiary measurement are not deployed.

## Atomic claims implementation slice

AT-CONT-002 atomic claim transaction, unique fencing identifiers, lease eligibility and expiry checks, overlap prevention, and real two-clone Git contention tests are implemented on the task branch; exact-head CI required before promotion. The former local acknowledgement path is disabled. Authenticated actor binding and automatic execution adapter remain separate gates; no unattended live claims authorized.

**Atomic claim slice: VERIFIED MERGED.** PR #35 merged at `17092a1b484908bf44564cdf9956d96bf0742ac4`; Message Routing Validation 50457378219 and Governance Contract Audit 50457378199 passed on exact PR head. The existing queue intake advanced main during implementation and its event was preserved. No live claims or automatic execution are enabled; authenticated actor binding and trusted adapter are next. Feature-branch CI failure intake requires scoping to main to avoid false production exceptions.
