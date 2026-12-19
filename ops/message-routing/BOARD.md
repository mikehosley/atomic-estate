# Atomic Taxonomy — Message Board

**Purpose:** One place for the operator and every AI worker to send, receive, and follow messages that move work forward.

## How the board works

- There is one board for people and AI workers. Nobody uses a separate human or AI message board.
- Every message is written in ordinary language. Do not use unexplained technical terms, abbreviations, shorthand, slogans, or decorative descriptions.
- Each message states who sent it, who must act, what action is required, its current status, and what happens next.
- Questions, approvals, blockers, instructions, acknowledgements, and results all appear on this same board.
- A message may be stored as Markdown or JSON. These are two ways to represent the same message. They must not become separate records or conversations.
- The board displays the message in a readable form. Structured fields support routing, status changes, retries, and reporting.
- Work instructions and project decisions stay in their authoritative project files. A board message points to those files instead of creating another copy.

## What a message must say

1. **From:** the person or worker sending the message.
2. **To:** the person or worker expected to act.
3. **Action:** the specific work required, written as a direct instruction.
4. **Status:** waiting, accepted, in progress, needs approval, blocked, completed, failed, or cancelled.
5. **Next step:** the next action and who is responsible.
6. **Evidence:** a link to the result when work is reported complete.

Include a due time only when one is genuinely required. Explain any blocker in plain language and say exactly what is needed to clear it.

## Board rules

- A message is not complete just because it was sent or read.
- The receiving worker confirms that the work has been accepted.
- The worker reports completion with a link to evidence, such as a GitHub commit or successful test.
- If the worker cannot proceed, the worker posts the reason and the exact help or decision needed.
- Approval requests remain visible until the operator approves or declines them.
- Failed messages remain visible. They are not silently discarded.
- Updates change the status of the existing message. Do not create competing copies of the same request.
- Routine work continues between the 4 AM and 4 PM reports. Those times are reporting checkpoints, not working hours.
- The board does not grant permission to spend money, change access, release production work, take irreversible action, or alter protected systems. Those actions require the operator's approval.

## Current implementation status

The message format, queue records, and routing rules have been committed to GitHub. The live board display and automatic delivery service have not yet been built. Until they are built and tested, messages are stored in the GitHub records and must not be described as automatically delivered.

## Source records

- Current message queue: `ops/message-routing/queue.json`
- Message format: `ops/message-routing/message.schema.json`
- Queue format: `ops/message-routing/queue.schema.json`
- Message history format: `ops/message-routing/event.schema.json`
- Delivery and failure rules: `ops/message-routing/ROUTING_CONTRACT.md`
