# Atomic Taxonomy — Shared Board Operating Rules

The generated status board is BOARD.md; do not edit it manually.

## Single source of truth
- GitHub queue.json is current message state; events.jsonl is append-only history.
- BOARD.md is a deterministic generated view, never a separate task database.
- Chat, email, spreadsheets, and external dashboards may notify or display state but cannot become competing authorities.
- One message represents one action or decision. Update its existing ID rather than creating duplicates.

## Required signal
Every active message must state one accountable owner, one action, one status, one next step, and evidence or the exact blocker. Detailed instructions and logs stay in linked task records.

## Blocker discipline
Perform one bounded discovery pass across authorized sources. Record what was actually checked. If unavailable, mark BLOCKED with one unblock action and owner. Do not repeat unchanged searches or re-request the same input.

## Human-only authority
Human approval is required for spending, budgets, purchases, hiring, legal commitments, permission changes, production releases, irreversible actions, and AssetOS changes. AI workers may prepare analysis but cannot approve or execute these actions.

## AssetOS isolation
AssetOS is PRESERVE / DO NOT RETIRE. This workflow has no authority to modify, migrate, or retire it. Any task reference to AssetOS is rejected.

## Business clocks
Publishing uses Eastern Time; holding company uses Pacific Time; Asia operations uses Asia time. Store timestamps in UTC and render timezone context in reporting.

## Delivery truth
A queue record is not proof of delivery. No automatic dispatch is claimed until an authorized worker runtime and delivery adapter are implemented, credentialed, and tested.
