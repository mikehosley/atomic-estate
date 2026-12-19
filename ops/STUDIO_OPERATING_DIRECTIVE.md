# Studio operating directive

Owner authorized: 2026-12-19. Scope: Studio construction only; pause unrelated projects without deleting assets. AssetOS remains independent and protected.

## Operational authority
GitHub is the sole authoritative operational record. Chat, Gmail and Drive are transport or asset interfaces, not competing queues. An instruction, assignment, completion, failure or handoff has operational standing only when recorded in GitHub. Use existing canonical queue, claim, event, evidence and handoff mechanisms; do not create parallel ledgers.

## Build cycle
Every worker reads current repository state and execution queue, selects the highest-priority eligible unfinished Studio block, obtains the existing claim or lease, builds a bounded artifact, tests it, commits it, records evidence and releases or hands off the claim. If blocked, record the exact blocker and select another eligible block. Avoid duplicate work, repeated discovery and human message relaying. Preserve existing approval gates for reserved decisions, production releases, permissions and spending.

## Primary metric
Verified Studio blocks completed per reporting window (04:00 and 16:00 Asia/Phnom_Penh). Count each unique block ID once, at its first verified completion, only with committed artifact, acceptance criteria met and recorded test or review evidence. Do not count plans, messages, duplicate commits, unverified work or failed tests. Report accepted blocks, evidence links, blockers and next eligible work using the existing BI cycle; missing evidence is unknown, not zero or success. Do not invent a parallel reporting ledger.

## Healthy Studio acceptance
A block must improve usable capability or repair a demonstrated deficiency. Preserve reproducibility, security, maintainability, clear interfaces, recoverability, observability and capacity for onboarding and retaining tools, workers and assets. Prefer small independently testable blocks; do not trade health for throughput. Dogfood the Studio to build the Studio: defects encountered become GitHub repair tasks with evidence and acceptance criteria.

## Activation
Applies to ChatGPT, Gemini and Studio workers when adopted into their execution entrypoints. Existing draft PR and CI gates remain intact. Repository publication alone does not demonstrate runtime enforcement; verify worker adoption and reporting integration separately.
