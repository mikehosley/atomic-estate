# Atomic Taxonomy — Global Publishing Operating Model

**Status:** Owner-directed operating baseline  
**Applies to:** Publishing, holding company oversight, Asia operations, studio production, and AI workers  
**Authority:** GitHub project records and the shared message board

## 1. One company, three clocks

Atomic Taxonomy operates across three business clocks. These are three operating responsibilities, not three separate message systems.

### American publishing clock — Eastern Time

**Primary locations:** New York and Detroit  
**Responsible function:** Publishing operation

This clock sets publishing direction and delivery priorities. It is responsible for:
- Editorial and publishing priorities.
- Decisions about what is published and when.
- Instructions to the studio and production teams.
- Review and acceptance of publishing deliverables.
- YouTube publishing schedule, release priorities, and distribution.
- Commercial and customer delivery requirements.

The studio receives production work at the direction of the American publishing operation. It does not independently change publishing priorities or invent a release schedule.

### Holding company clock — Pacific Time

**Primary location:** Los Angeles  
**Responsible function:** Holding company and advisory board

This clock is an extended executive decision window after the New York publishing day. On most business days, it remains active for approximately three additional business hours after the New York business day closes. This is an operating target, not a guarantee that a decision-maker is available every day.

It is responsible for:
- Closing open business carried forward from New York.
- Reviewing matters escalated by the publishing operation and Asia desk.
- Advisory board matters, papers, decisions, and follow-up.
- Subsidiary performance and reporting.
- Financial and operational review.
- Capital outlay decisions, budget approvals, and other executive decisions reserved to authorized humans.
- Business risks, ownership matters, strategic direction, and accountability.

The Asia desk prepares decision requests with the business reason, amount or commitment, alternatives, impact, recommendation where requested, and the exact approval needed. AI workers may analyze and prepare a request, but may not approve capital expenditure or make a decision reserved to a human.

The holding company clock does not replace the publishing clock or the Asia operations desk. Its extended window is intended to prevent important business from waiting another full day simply because the New York publishing day has ended.

### Asia operative and clearinghouse desk — Asia operations time

**Responsible function:** Daily coordination and execution

This desk is the central operating and clearinghouse function. It:
- Receives and records instructions from the American publishing operation and holding company.
- Places approved work into the shared execution queue.
- Assigns work to the appropriate worker, AI provider, production process, or subsidiary.
- Tracks acceptance, progress, questions, approvals, blockers, and delivery.
- Coordinates studio work against American publishing instructions.
- Checks production outputs against the requested delivery requirements.
- Makes completed outputs and evidence available to the American publishing operation.
- Prepares the two daily reports.
- Maintains one current operating record for all three clocks.

The Asia desk coordinates and checks execution. It does not take editorial, commercial, legal, ownership, or holding-company decisions away from their authorized American functions.

## 2. One shared message board

The operator, publishing staff, holding company representatives, studio workers, and AI workers use the same board.

There are no separate human and AI boards and no separate regional message histories.

Every message states in ordinary language:
- Who sent it.
- Who must act.
- What needs to be done.
- Which business function owns the decision.
- Its current status.
- The next action and responsible person or worker.
- The required delivery time, when one applies.
- Evidence or a link to the completed output.

The same message may be displayed in Markdown and stored as JSON. It remains one message with one identifier and one status.

## 3. The two daily Asia reports

The reporting times are fixed at 4:00 AM and 4:00 PM on the Asia operations desk clock. They are handoff points, not working-hour limits. Work continues between reports and urgent issues are raised immediately.

### 4:00 AM — American evening wrap

This report is the close-of-day handoff for the American publishing operation.

It must show:
1. Instructions received from the American publishing operation.
2. Work completed during the Asia operating cycle.
3. Studio and YouTube production outputs ready for review or release.
4. Items delivered, with links and evidence.
5. Work still in progress and its expected completion.
6. Blockers, questions, and decisions needed from the American publishing operation.
7. The next production and publishing priorities already authorized.

The report is intended to be available for the American publishing team at the end of its working day. In New York and Detroit, the local equivalent is late afternoon or early evening depending on daylight saving time.

### 4:00 PM — American morning orientation

This report is the start-of-day handoff for the American publishing operation.

It must show:
1. What the studio and production processes completed during the Asia work cycle.
2. YouTube pipeline outputs ready for review, scheduling, or release.
3. Finished files, source records, captions, voice tracks, thumbnails, metadata, and publishing packages that are actually available.
4. Quality checks passed and checks still outstanding.
5. Items that missed their expected delivery and the reason.
6. Decisions or instructions needed from New York or Detroit.
7. The next work that the studio and Asia desk will execute under existing instructions.

The report is intended to be available when the American publishing team wakes and begins its day. In New York and Detroit, the local equivalent is early morning. Daylight saving time changes the displayed local hour; it does not change the Asia report time.

## 4. Studio production rules

- The American publishing operation provides the production request, priority, intended audience, required outputs, and delivery deadline.
- The Asia desk records the request and confirms that it is complete enough to execute.
- The studio executes the request and records each output against the originating message.
- The Asia desk checks that required files and evidence exist before reporting an output as ready.
- The American publishing operation reviews and accepts publishing deliverables.
- Changes to editorial direction, release priority, or commercial requirements return to the American publishing operation for decision.
- Production must not silently substitute a different deliverable or mark an incomplete package as ready.
- Production can continue around the clock when authorized. The reports summarize work; they do not start or stop it.

## 5. Three-clock time handling

Store each event timestamp in UTC. Display it in the relevant business clocks:
- Eastern Time: `America/New_York` for New York and Detroit.
- Pacific Time: `America/Los_Angeles` for Los Angeles.
- Asia operations time: `Asia/Phnom_Penh` as the technical time-zone identifier for the Asia desk.

Use time-zone databases so daylight saving changes are handled automatically. Do not hard-code a fixed offset for Eastern or Pacific time.

The board and reports must label times by business function, not by a city name for the Asia desk:
- **Publishing clock — Eastern Time**
- **Holding company clock — Pacific Time**
- **Asia operations desk — local operating time**

The 4:00 AM and 4:00 PM report schedules are fixed to the Asia operations desk. Their corresponding Eastern and Pacific times are calculated for each date and shown in the reports.

## 6. Decision ownership

| Matter | Decision owner | Asia desk responsibility |
|---|---|---|
| Editorial direction and publishing priorities | American publishing operation | Record, route, execute authorized work |
| Studio production request and delivery order | American publishing operation | Coordinate, track, check outputs |
| YouTube release and publication approval | American publishing operation | Prepare and report release package |
| Holding company strategy and oversight | Holding company / advisory board | Prepare information and track decisions |
| Subsidiary reporting and accountability | Holding company | Gather verified operating evidence |
| Daily work coordination | Asia operative and clearinghouse desk | Own queue, routing, status, and handoffs |
| Legal, financial, access, and irreversible actions | Authorized company decision-maker | Hold for explicit approval |

## 7. What counts as delivered

An item is delivered only when:
- The requested files or outputs exist.
- The output is linked from the originating message or task.
- Required checks are recorded.
- Any missing elements are stated.
- The responsible American function can access the output.
- The status is updated on the shared board.

A report must distinguish **ready for review** from **approved for publication**. The Asia desk must not imply that a production output has been published or approved unless there is evidence.

## 8. Operating principle

One company. Three clocks. One shared board. One current record of work.

American publishing directs what is to be published. The holding company provides oversight. The Asia desk coordinates and clears execution. The studio produces against authorized American inputs. The two daily reports connect these functions without requiring people to reconstruct work from separate conversations.

## 9. Managerial intelligence extension

AT-MGMT-001 (`governance/MANAGERIAL_INTELLIGENCE_OPERATING_STANDARD.md`) governs hybrid management, human acceleration, protected beneficiaries, competitive deliberation, throughput independence, and executive metadata. The three clocks, decision owners, existing promotion gates and single board remain authoritative. Both reporting cycles include evidence-only managerial metadata; unmeasured outcomes remain unknown. This extension grants no new execution authority.
