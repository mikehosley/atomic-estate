# Atomic Taxonomy — Worker Handoff

**Last handoff update:** 2026-12-19  
**Current phase:** AT-MSG-001 controlled message board implementation; AT-CURR-PAYLOAD-001 remains parked as BLOCKED.

## Cross-provider continuity contract

All AI providers follow `ops/continuity/WORKER_CONTINUITY_CONTRACT.md` and validate `ops/continuity/handoff.current.json` before work. Each provider verifies its own GitHub access; no provider inherits another provider's permissions or memory. Use a separate task branch, record a worker claim, verify the branch head before writing, and close with a committed structured handoff. The machine-readable packet is validated by `.github/workflows/governance-contract-audit.yml`.

## Boot contract

**Studio-only owner directive (2026-12-19):** `ops/STUDIO_OPERATING_DIRECTIVE.md` governs current work selection and verified block throughput. It supersedes unrelated project priorities below without deleting their records. Use the existing queue and claims; no parallel execution systems.

Every AI worker must read these records before acting:
1. `state/CURRENT_STATE.md`
2. `ops/EXECUTION_QUEUE.md`
3. `ops/HANDOFF.md`
4. `governance/DECISION_REGISTER.md`
5. `ops/CONNECTION_REGISTRY.md`
6. `governance/GLOBAL_PUBLISHING_OPERATING_MODEL.md`
7. `ops/message-routing/BOARD.md`
8. `ops/continuity/WORKER_CONTINUITY_CONTRACT.md`
9. `ops/continuity/handoff.current.json`
10. `ops/STUDIO_OPERATING_DIRECTIVE.md`

Then:
- Verify the current repository head and inspect relevant files/workflows.
- Reconcile all proposed work against active queue items and decisions.
- Check whether referenced tasks are DONE, SUPERSEDED, BLOCKED, or still active.
- Do not treat conversation history as current project truth.
- Do not repeat a previously attempted inaccessible route when the Connection Registry records it as unavailable.

## Shared board operating rule — DEC-AT-009

- The board is an action/decision interface, not a transcript archive.
- Every active message has one owner, one action, one status, one next step, and one evidence reference or exact blocker.
- For missing inputs: perform one bounded search of authorized sources, record results, then either verify and proceed or issue one blocker with the exact missing item and one owner/action. Do not repeat requests or unchanged searches.
- Humans and AI workers use the same rules. Detailed analysis and logs stay in linked records; update existing message IDs rather than creating duplicates.
- Bulletin notice: ops/message-routing/notices/2026-12-19-board-signal-rule.md.
- The control-plane foundation is merged into main as 71bdc726aa109bb591d9813f409f95adbc5cd158. PR validation run 50428477689 passed 11 unit tests and base-branch queue/event checks. Post-merge push CI run 50428547176 SUCCESS with 13 unit tests and previous-commit queue/event validation. Automatic dispatch is not live.

## Global operating model now recorded

- Three business clocks are defined in `governance/GLOBAL_PUBLISHING_OPERATING_MODEL.md`:
  - American publishing clock — Eastern Time, New York and Detroit.
  - Holding company clock — Pacific Time, Los Angeles. It is an extended executive decision window, remaining active for approximately three additional business hours after the New York publishing day closes on most business days. It closes open New York business and handles escalated executive decisions.
  - Asia operative and clearinghouse desk — Asia operations time.
- The 4:00 AM Asia operations desk report is the American evening wrap.
- The 4:00 PM Asia operations desk report is the American morning orientation, led by verified studio and YouTube outputs.
- The studio acts on American publishing instructions. It does not invent publishing priorities or release decisions.
- The shared board serves the operator, publishing operation, holding company, studio, Asia desk, and AI workers.
- The message schema requires business function, decision owner, plain-language subject, action, and next step.
- Both scheduled report instructions were updated successfully:
  - `6b25ca55a92c8191874f88aff4d7ef8c` — 4:00 AM American evening wrap.
  - `6b25ca4f26648191bbede59f06669dee` — 4:00 PM American morning orientation.
- The report templates are in `ops/reports/`.
- The board interface and automatic delivery service are not yet implemented or tested. Do not claim that messages are automatically delivered.

## Other current verified position

- Apps Script governance standard, project manifest, local bulk-capture tooling, and browser-based standalone capture utility exist in the repository.
- Browser capture has explicit failure tracking and does not report completion while outstanding failures remain.
- Browser capture scope is standalone Apps Script projects visible to the authorized account. Container-bound Apps Script projects attached to Sheets or Docs remain outside its discovery scope.
- No live Workspace capture, complete Workspace script inventory, trigger/deployment audit, or runtime parity is claimed.
- AssetOS remains **PRESERVE_DO_NOT_RETIRE** and is excluded from forced migration or retirement.
- CI is verified green on latest browser-capture change `14d56257bb4949ee04d39cdcbf9b6ae9a029ff2f`: Apps Script Governance run `50415225529`.

## Supersession check

- `W1-VERIFY-001` is reported by the operator as superseded. Do not report it as open. Its exact replacement identifier is not yet verified in the repository; confirm the replacement from current source evidence before adding a link. Conversation history alone is insufficient to establish the replacement.

## Next action to resume

**AT-MSG-001 — Complete CI verification and harden the transition/event enforcement before building the operator interface or delivery adapter.**

AT-CURR-PAYLOAD-001 remains BLOCKED and parked. Resume it only when the actual archive becomes accessible through one authorized source location.

One bounded discovery pass completed on 2026-12-19:
- Inspected the recursive `main` tree of `mikehosley/atomic-estate` (7,721 paths; no curriculum archive, ZIP, or source-library payload present).
- Inspected the `curriculum/` paths: only the manifest, schema, validator, and workflow are present; no payload file is present.
- Searched the `mikehosley/atomic-estate` and `mikehosley/atomic-estate-workshop` GitHub code indexes for the K–12 English archive, curriculum ZIP, English atom bank, and curriculum source library; no results were returned.
- Searched the user's Library for the K–12 curriculum archive and source package; no relevant archive was surfaced.
- The current state record says Google Drive connector access is administrator-disabled. No Drive contents were inspected.

Current manifest `curriculum/manifests/k12-english-core.manifest.json` still points to `external/curriculum/k12-english-core-v0.1.0.zip` with `size_bytes: 0` and the SHA-256 of an empty file. This is a placeholder, not a verified payload. It was not altered.

**Single unblock action:** the operator must make the canonical archive available through one authorized source location (for example, an accessible GitHub path or enabled storage connection). Once available, the next worker must ingest the actual bytes, calculate SHA-256 and byte size, record canonical URI/version, update the manifest, and run curriculum validation plus cross-pipeline provenance CI. Do not ask separately for hash, size, and URI when the actual archive can be read.

AT-MSG-001 is IN_PROGRESS on feat/at-msg-001-control-plane. The initial commit series does not touch AssetOS; AssetOS remains PRESERVE_DO_NOT_RETIRE. No automatic delivery is live.

## Close contract

The structured handoff packet at `ops/continuity/handoff.current.json` is mandatory. Do not declare a provider switch complete while the next action, source commit, branch, remaining work, or blockers exist only in chat.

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

## AT-MGMT-001 build handoff — supersedes stale PR #30 status above

Verified main at build start: `de62c0096502150bb99fbf46e604229f3bd02eae` (PR #30 merged). Management architecture build on `feat/at-mgmt-001-managerial-intelligence`: operating standard, policy, reporting integration and tests. Next action: verify exact-head PR CI and promote only if green and authorized. Then resume authenticated identity and atomic task claims; no unattended execution before those controls. AssetOS untouched; curriculum archive blocker remains parked.

## Deployment closeout

PR #33 merged at `c15b7f536a8d8b99c8b0cecbb3d22e02ac2c5fb5`; exact-head Governance Contract Audit 50456768554 and Packet Validation 50456768555 passed. Next action: implement authenticated actor binding and collision-safe atomic task claims on an isolated branch, after checking main and existing branches. No automatic release or spending. AssetOS untouched.

## Atomic claims slice

AT-CONT-002: `ops/message-routing/claim_transaction.py` atomically publishes queue, ledger and board with a pinned expected ref. Claim fencing and race tests are in the routing suite. Verify exact-head CI before promotion; then implement authenticated actor binding and wire trusted execution adapter. No external side effects or live claims authorized by this slice.

## Atomic claims closeout

PR #35 merged at `17092a1b484908bf44564cdf9956d96bf0742ac4`; Message Routing Validation 50457378219 and Governance Contract Audit 50457378199 passed on exact PR head. Next: authenticated actor binding and trusted execution adapter; scope non-main CI failure intake to avoid production exception pollution. Post-merge routing validation run 50457434421 must be checked. Preserve existing queue entry and AssetOS.
