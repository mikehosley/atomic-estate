# Assumptions and Measurement Model
## No invented revenue forecasts

**Status:** Measurement specification. Baselines must be collected during the pilot.

## 1. Revenue is not reach

Keep these concepts separate:

- **Reach:** impressions, unique viewers, video views.
- **Attention:** watch time, average view duration, returning viewers.
- **Learning engagement:** lesson starts, meaningful task completion and quality of learner response.
- **Teacher adoption:** lesson located, prepared, taught and reused.
- **Commercial activity:** product page visits, checkout starts, completed purchases, refunds and repeat purchases.
- **Contribution:** receipts after fees, refunds and variable costs.

A million impressions can produce no educational value or sustainable revenue. A small number of teachers who repeatedly use and recommend a lesson may be more valuable than a large passive audience.

## 2. Required event definitions

| Event | Definition | Must not be confused with |
|---|---|---|
| video_view | Platform-defined view | Unique learner or completed lesson |
| lesson_open | Lesson page opened | Learning completed |
| task_attempt | Learner attempts a defined task | Mastery |
| task_complete | Learner submits/finishes defined task | Attainment without rubric |
| teacher_preview | Teacher opens a preview | Classroom use |
| teacher_taught | Teacher confirms a lesson was taught | Verified student outcome |
| purchase | Payment settled and order fulfilled | Revenue after refunds/fees |
| refund | Refund issued or chargeback accepted | Product defect necessarily |
| repeat_use | Same authorised teacher uses another lesson in a later period | Retention unless cohort and period defined |

Avoid tracking children across unrelated services. Where educational measurement is necessary, use school-approved, minimal and appropriately de-identified data.

## 3. Unit economics

For each SKU and channel, calculate:

`Net contribution per order = net settlement − refund/chargeback cost − variable fulfilment − variable support − attributable production cost`

Keep fixed operating costs outside the per-order calculation, then calculate break-even:

`Break-even orders = fixed pilot cost ÷ average contribution per order`

Do not combine different channels' fees into a single average if the economics differ.

## 4. Pricing experiments

Use one test at a time, with a defined audience and period. Example experiments:
- single lesson at US$1 versus US$2;
- mini-unit at US$5 versus US$7;
- teacher pack with a free preview versus no preview;
- individual teacher licence versus school enquiry route.

These are experiments, not price recommendations or known willingness to pay. Keep free learning useful. Do not charge a child directly or introduce pressure inside a lesson.

## 5. Channel comparison worksheet

For each channel, record:
- seller-country eligibility;
- payout destination and currency;
- gross price;
- fixed and percentage fees;
- tax collected/remitted by platform;
- seller's own tax obligations;
- refunds and chargebacks;
- exclusivity;
- customer data portability;
- file protection and delivery;
- accessibility and support;
- licence terms;
- actual net settlement.

## 6. Minimum dashboard

Weekly:
- content published and review status;
- production hours and cost;
- video reach and attention;
- free lesson starts and meaningful completions;
- teacher previews, confirmed classroom uses and repeat uses;
- purchases, refunds, chargebacks and net settlement;
- contribution by SKU and channel;
- support minutes and defect count;
- privacy/safeguarding incidents and complaints.

Monthly:
- cohort retention for adult teachers (only with lawful, disclosed measurement);
- product-level contribution;
- price-test result;
- quality corrections;
- accessibility issues;
- decision: stop, fix, continue or scale.

## 7. Decision thresholds

Set numerical thresholds only after a baseline period and actual cost quotes. At minimum:
- **Quality gate:** no unresolved critical factual, curriculum, rights or safeguarding defects.
- **Delivery gate:** all test purchases delivered and refunded correctly.
- **Teacher gate:** teachers can find and run the lesson with acceptable friction.
- **Economic gate:** positive contribution at a price customers actually pay, or a consciously funded subsidy with a defined sponsor.
- **Scale gate:** support, correction and production capacity remain within the approved cost ceiling.

## 8. Data minimisation

Store business events, not unnecessary child profiles. Do not collect exact birth dates, precise location, sensitive attributes, personal voice recordings or unrelated browsing behaviour for commercial analytics. Separate teacher account records from student learning records. Retention and deletion schedules must be explicit.
