# Studio construction control

The canonical message-routing queue and event ledger remain authoritative. This blueprint is a reference, not a second queue.

## Current blueprint

| Work package | Dependency | Independent work | Evidence required |
|---|---|---|---|
| Bulletin interface | canonical queue | read, filter, refresh, blueprint navigation | runtime test |
| Bidirectional submissions | authenticated actor and routing engine | schema and synthetic transaction tests | authenticated receipt and ledger event |
| Voice PCM | local synthetic fixtures | packetization and reconstruction | roundtrip and corruption tests |
| Legacy Voice recovery | Workspace access | inventory schema and adapter interfaces | source references and verified extraction |
| Provider adapters | provider credentials for live calls | mock contract tests | authenticated acceptance and result |

## Construction rules

Humans and AI use the same task references and blueprint revisions. Publish proposed changes with scope, dependencies, acceptance criteria and evidence references. Submit assignments, acknowledgements, blockers and completion through the canonical routing engine. Never mutate queue or generated board directly. A blocked dependency affects only dependent work; select other authorized ready work within capacity and lease limits. Do not treat synthetic tests as live completion. Preserve owner access and existing release boundaries.

## First coordination request

Recover the legacy Voice archive through the authorized Workspace specialist. Return source inventory, reusable components, versions, dependencies and gaps. This is a proposed request, not an enqueued or delivered assignment.
