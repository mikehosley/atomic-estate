# Atomic Taxonomy — Shared Message Board

**Purpose:** One place for the operator, publishing operation, holding company, studio, Asia operations desk, and every AI worker to send, receive, and follow messages that move work forward.

## How the board works

- Everyone uses the same board. There is no separate board for people, AI workers, regions, or departments.
- Every message is written in ordinary language. Do not use unexplained technical terms, abbreviations, shorthand, slogans, or decorative descriptions.
- Each message states who sent it, who must act, what action is required, its current status, and what happens next.
- The board carries instructions, questions, approvals, acknowledgements, blockers, failures, and completed results.
- A message may be displayed as Markdown or stored as JSON. These are two forms of the same message. They must share one message identifier and one status.
- Work instructions and company decisions stay in their authoritative project files. A message points to those files instead of making another copy.

## The three business clocks

1. **Publishing clock — Eastern Time:** New York and Detroit. Owns editorial direction, publishing priorities, studio instructions, YouTube release priorities, and acceptance of publishing deliverables.
2. **Holding company clock — Pacific Time:** Los Angeles. Owns holding company oversight, advisory board matters, subsidiary reporting, business performance, and strategic decisions. On most business days it remains active for approximately three additional business hours after the New York publishing day closes. It closes open New York business and handles executive decisions reserved to authorized humans.
3. **Asia operative and clearinghouse desk — Asia operations time:** Receives and routes instructions, coordinates execution, tracks work, checks outputs, manages handoffs, and prepares the two daily reports.

The Asia desk coordinates execution. It prepares executive decision requests with the business reason, amount, alternatives, impact, and exact approval needed. AI workers may prepare analysis but cannot approve capital outlay, budgets, major purchases, hiring, or commercial commitments reserved to humans. The Asia desk records the human decision and routes the approved action. It does not take publishing or holding company decisions away from their authorized owners.

## What every message must say

1. **From:** the person, team, or worker sending it.
2. **To:** the person, team, or worker expected to act.
3. **Business function:** publishing, holding company, studio, or Asia operations.
4. **Action:** the specific work required, written as a direct instruction.
5. **Status:** waiting, accepted, in progress, needs approval, blocked, completed, failed, or cancelled.
6. **Next step:** the next action and who is responsible.
7. **Due time:** include when one applies, displayed in the sender's and recipient's business clocks.
8. **Evidence:** a link to the result when work is reported complete.

## The two daily reports

- **4:00 AM Asia operations desk report — American evening wrap.** Summarizes instructions received, work completed, production outputs, deliveries, open work, blockers, decisions needed, and the next authorized priorities.
- **4:00 PM Asia operations desk report — American morning orientation.** Summarizes completed studio work, YouTube pipeline outputs ready for review or release, quality checks, missed deliveries, decisions needed, and the next authorized work.

These are reporting handoffs, not limits on working hours. Urgent issues are raised immediately. Routine authorized work continues between reports.

The reports show the equivalent local time for the Eastern publishing clock and Pacific holding company clock. Daylight saving changes are calculated automatically.

## Executive decisions requiring a human

When a project needs an executive decision, the Asia desk keeps the request on the shared board until an authorized human decides. The request must state:
- The project and the business outcome.
- The decision required.
- The amount and currency, if money is involved.
- Whether the cost is one-time or recurring.
- The reason the decision is needed now.
- Available alternatives, including doing nothing.
- Expected benefit, risk, and effect on current commitments.
- Proposed funding source or budget, if known.
- The date by which a decision is needed.
- The person authorized to approve or decline.

AI workers may gather facts, compare alternatives, prepare forecasts, and identify risks. They must not approve spending, commit the company, or represent a recommendation as a decision. The human decision and its date must be recorded on the same message before the approved work is assigned.

## Board rules

- A message is not complete just because it was sent or read.
- The receiving person or worker confirms acceptance.
- Completion requires a link to evidence, such as a GitHub commit, production file, delivery package, or successful test.
- If work cannot proceed, the responsible worker states the reason and the exact help or decision needed.
- Approval requests remain visible until the authorized decision-maker approves or declines them.
- Failed messages remain visible. They are not silently discarded.
- Updates change the existing message's status. Do not create competing copies of the same request.
- The board does not grant permission to spend money, change access, release production work, take irreversible action, or alter protected systems. Those actions require the authorized person's approval.
- A production output marked ready for review is not automatically approved for publication.

## Current implementation status

The shared board rules and message records are committed to GitHub. The three-clock operating model and report definitions are being recorded. The live board display and automatic delivery service have not yet been built and tested. Do not claim messages are automatically delivered until that work is complete.

## Source records

- Global publishing operating model: `governance/GLOBAL_PUBLISHING_OPERATING_MODEL.md`
- Current message queue: `ops/message-routing/queue.json`
- Message format: `ops/message-routing/message.schema.json`
- Queue format: `ops/message-routing/queue.schema.json`
- Message history format: `ops/message-routing/event.schema.json`
- Delivery and failure rules: `ops/message-routing/ROUTING_CONTRACT.md`
