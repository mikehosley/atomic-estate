# Atomic Taxonomy — Decision Register

**Register type:** Append-only decision history  
**Authority:** Owner-approved decisions recorded here  
**Last updated:** 2026-12-19

This register records durable operating decisions. Add new entries; do not silently rewrite or delete prior decisions. If a decision changes, append a superseding entry that identifies the earlier decision and its effective date.

## DEC-AT-001 — GitHub is authoritative project memory

- **Status:** ACTIVE
- **Decision:** GitHub is the authoritative source for Atomic Taxonomy project state, specifications, decisions, execution queues, connection boundaries, handoffs, source code, and audit evidence.
- **Rationale:** Conversation history is not a reliable project database. It is costly to reconstruct, may be stale, and is not portable across AI providers.
- **Consequences:** AI workers read current records at startup and write back durable changes before handoff.

## DEC-AT-002 — AI workers are stateless and provider-independent

- **Status:** ACTIVE
- **Decision:** ChatGPT, Gemini, Claude, Grok, Muse, and future models are interchangeable workers, not owners of project memory. No provider-specific conversation history or token allocation is a system dependency.
- **Rationale:** Prevent context lock-in, stale task state, and provider capacity bottlenecks.
- **Consequences:** Tasks must contain sufficient context, inputs, expected outputs, execution route, and acceptance criteria in GitHub. A replacement worker must be able to resume from the durable records.

## DEC-AT-003 — Five durable records define continuity

- **Status:** ACTIVE
- **Decision:** Maintain these five canonical records:
  1. `state/CURRENT_STATE.md`
  2. `governance/DECISION_REGISTER.md`
  3. `ops/EXECUTION_QUEUE.md`
  4. `ops/CONNECTION_REGISTRY.md`
  5. `ops/HANDOFF.md`
- **Rationale:** Separate current facts, durable decisions, executable work, integration capabilities, and session handoff.
- **Consequences:** Every worker follows the boot and close sequences documented in the repository.

## DEC-AT-004 — AssetOS preservation fence

- **Status:** ACTIVE; owner-directed preservation constraint
- **Decision:** AssetOS remains an independent system with disposition `PRESERVE_DO_NOT_RETIRE` and `retirement_eligible: false`.
- **Rationale:** AssetOS must remain intact and independently operable. Shared utility extraction is not permission to migrate or retire it.
- **Consequences:** No deletion, flattening, replacement, forced merge, or retirement. Any proposed change must preserve the independent system and undergo dependency review.

## DEC-AT-005 — Continuous work; two consolidated reporting checkpoints

- **Status:** SUPERSEDED IN PART by DEC-AT-008
- **Decision:** The user may initiate, redirect, or approve work at any time. Authorized automation and workers should advance tasks between the 4:00 AM and 4:00 PM reporting checkpoints.
- **Rationale:** Reporting times should reduce interruption, not restrict operating hours.
- **Consequences:** Consolidate routine reporting at the two checkpoints; surface urgent blockers or approvals promptly. Do not imply that scheduled reports alone provide a continuously running worker.

## DEC-AT-006 — Evidence before status claims

- **Status:** ACTIVE
- **Decision:** Report completion, capture, inventory, CI health, and runtime parity only when supported by current evidence.
- **Rationale:** Avoid false completion signals and stale status.
- **Consequences:** Distinguish VERIFIED, PENDING, BLOCKED, SUPERSEDED, and UNKNOWN. A green CI run does not establish production runtime parity.

## DEC-AT-007 — Superseded work must not remain operationally open

- **Status:** ACTIVE
- **Decision:** When a task or requirement is replaced, mark the old item SUPERSEDED, record the replacement identifier and evidence where known, and remove it from the active queue.
- **Rationale:** Historical context must not be mistaken for current work. Example: W1-VERIFY-001 must not continue to be reported as open if it has been superseded.
- **Evidence note:** The user identified W1-VERIFY-001 as a stale example. The exact replacement identifier and superseding evidence have not yet been verified in this repository; do not invent them.
- **Consequences:** Queue reconciliation is required during worker boot. Old chat messages cannot reopen a superseded task.

## DEC-AT-008 — Three business clocks and one global publishing operation

- **Status:** ACTIVE
- **Date:** 2026-12-19
- **Supersedes:** The location-specific reporting label in DEC-AT-005. The two daily reporting checkpoints remain in force.
- **Decision:** Atomic Taxonomy operates through three distinct business clocks and one shared message board:
  1. **American publishing clock — Eastern Time, New York and Detroit:** owns editorial direction, publishing priorities, studio instructions, YouTube release priorities, and acceptance of publishing deliverables.
  2. **Holding company clock — Pacific Time, Los Angeles:** owns holding company oversight, advisory board matters, subsidiary reporting, business performance, and strategic decisions.
  3. **Asia operative and clearinghouse desk — Asia operations time:** receives and routes instructions, coordinates execution, tracks work, checks outputs, manages handoffs, and prepares the two daily reports.
- **Reporting decision:** The 4:00 AM Asia operations desk report is the American evening wrap. The 4:00 PM Asia operations desk report is the American morning orientation, leading with verified studio and YouTube production outputs available to New York and Detroit.
- **Studio direction:** Studio production acts on American publishing instructions. The studio does not independently invent publishing priorities or release decisions.
- **Time handling:** Store event times in UTC and display them in Eastern Time (`America/New_York`), Pacific Time (`America/Los_Angeles`), and Asia operations time (`Asia/Phnom_Penh`). The Asia desk is named by its operating function, not by a city-clock label. Apply daylight saving changes automatically to American clock displays.
- **Rationale:** A global publishing operation needs clear ownership across publishing, holding company governance, and daily execution. The Asia desk must operate as the clearinghouse rather than a separate publisher or a passive reporting location.
- **Consequences:** One message board serves the operator, publishing operation, holding company, studio, Asia desk, and AI workers. The two reports are standardized in `ops/reports/`. A production output marked ready for review is not automatically approved for publication.


## DEC-AT-009 — One-action shared board and anti-loop operating rule

- **Status:** ACTIVE
- **Date:** 2026-12-19
- **Decision:** The common bulletin board is an action and decision interface, not a transcript archive. Every active message must have one accountable owner, one testable action, one status, one next step, and one evidence reference or exact blocker. Detailed material stays in linked task records.
- **Decision:** For missing inputs and dependencies, workers perform one bounded search across authorized sources, record the sources and results, then either verify and proceed or issue one precise blocker with the single access/acquisition action and its owner. They must not repeat the same request or failed search unless a material condition changes.
- **Decision:** Humans and AI workers use the same board rules. Existing message IDs are updated; duplicate requests and low-information progress posts are not created. Completed work leaves the active view but remains in durable history.
- **Rationale:** Repeated input requests, duplicate messages, and verbose status narration create loops and bury decisions and work that needs action.
- **Consequences:** ops/message-routing/BOARD.md and ops/message-routing/ROUTING_CONTRACT.md define the operating rule. This decision does not claim that the live board display or automatic delivery service is implemented; it governs board use now and informs AT-MSG-001 implementation.
- **Scope boundary:** AssetOS remains PRESERVE_DO_NOT_RETIRE and is not modified by this decision.

## Change control

Append new decisions below with a unique ID, status, date, decision, rationale, supersedes/superseded-by links, and implementation consequences. Do not change the meaning of an active decision without a superseding entry.

## DEC-AT-010 — Hybrid managerial intelligence and protected beneficiary value

- **Status:** ACTIVE; owner-directed, 2026-12-19.
- **Decision:** Adopt AT-MGMT-001 as an extension of the global operating model: programmable management, competitive independent deliberation, cooperative authorized execution, human acceleration and teachable metadata, founder legacy, family succession, humanity and client benefit, protected substrate and multigenerational stewardship.
- **Rationale:** Remove avoidable serial communication and administrative bottlenecks while preserving ultimate human authority and evidence-based oversight.
- **Consequences:** Integrate the machine-readable policy and executive metadata into existing BI and report cycles. No new board, financial authorization, public disclosure of private succession records or AssetOS changes. Runtime capabilities beyond the initial reporting slice require separate verification.
