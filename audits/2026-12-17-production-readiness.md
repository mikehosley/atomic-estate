# Atomic Estate 2.0 — Production Readiness Record

**Assessment date:** 2026-12-17  
**Repository:** `mikehosley/atomic-estate`, branch `main`  
**Latest complete CI gate:** [Run 50026870643](https://github.com/mikehosley/atomic-estate/actions/runs/50026870643)  
**Disposition:** **Repository integrity pipeline PASS; learner-facing production release HOLD.**

## 1. Verified repository gates

The latest complete GitHub Actions run passed all configured jobs and steps.

| Gate | Verified result |
|---|---:|
| Source-native Markdown Atoms | 368 records; 368 unique IDs |
| Source-native required frontmatter | 368/368 |
| Source-native duplicate IDs | 0 |
| Catalogue source references | 338/368 resolved |
| Canonical Y1–9 mirrors | 275 records; 275 unique IDs |
| Structured canonical Cambridge Atoms | 627 JSON records |
| Structured canonical Atom IDs | 627 unique |
| ASB-PACKET-1 headers | 627/627 |
| Packet substance hashes | 627/627 verified |
| Sequence slot collisions | 0 |
| Packet/schema/reference errors | 0 |
| Global Atom registry | 1,022 unique IDs across 368 source-native, 27 new Year 10, and 627 structured records |
| Canonical Y1–9 mirror links | 275/275 resolve to their source Atom IDs |
| Year 10 canonical records | 29 active; 2 same-ID conflicts held |
| Senior lesson occurrences | 4,771 unique grade-scoped occurrences |
| Occurrence anchors | 340 SCSA code anchors resolve; 4,431 explicitly remain NOT-YET-SUPPORTED |
| A11/T-S1 spine rows | 273/273 resolve |
| WA spine sentence fidelity | 273/273 exact matches |
| Crosswalk Atom files and IDs | 326/326 resolve and match frontmatter |
| Crosswalk Atom parent references | 326/326 resolve |
| Crosswalk container files | 256/256 resolve |
| Cambridge framework base | 581 unique objectives |
| A11 objective references | 1,191/1,191 resolve |
| Coverage-map evidence classes | 581/581 reproduce; 0 mismatches |
| Integration schemas | 7/7 valid |
| Positive integration fixtures | 7/7 pass |
| Privacy/authority negative fixtures | 3/3 rejected as intended |
| Occurrence identity negative fixture | 1/1 rejected as intended |

The 1,022-ID registry is `index/atom-address-registry-2026-12-17.json`. It unifies source-native Markdown, new Year 10 canonical records and structured lexical JSON under one canonical Atom ID rule; the profile label describes serialization only. The 275 Y1–9 Markdown files are verified mirrors, not new identities. The 368-row source-native address index remains separately available at `index/rebuild-atom-address-index-2026-12-17.json`. Senior lesson occurrences have a separate registry at `index/senior-lesson-occurrence-registry-2026-12-17.json`; they are not Atoms.

## 2. Open production holds

### ATOM-CONFLICT-WA10ELAW1-A/B — Year 10 same-ID record conflicts

Two Year 10 records share IDs with earlier source-native records: `WA10ELAW1(a)` and `WA10ELAW1(b)`. The newer Year 10 rebuild records say they replace the JOB 1 records, but no governed supersession decision has yet been recorded. Both versions are preserved and each ID is represented once in the global registry with a conflict hold. See `audits/2026-12-17-year10-atom-identity-conflicts.json`.

**Required action:** confirm the authoritative replacement and record prior/replacement hashes, provenance, reviewer and effective date. Do not delete or silently overwrite either version.

### PROV-IELTS-001 — missing source provenance

Thirty senior-examination Atom records cite `ielts-distillation-2026-12-13.md`, which is not present in the repository. The full record list is in `audits/2026-12-17-source-provenance-exceptions.json`.

**Required action:** restore the exact source artifact from its authoritative location and verify its checksum/rights, or create a governed supersession record with the actual replacement source. Do not substitute a guessed source name or alter the 30 records to hide the break.

### Private runtime and learner data

The repository now has separate contracts for assessment events, objective outcome observations and voice-coaching events. These do not establish that a private runtime exists or is secure.

Before learner use, verify:
- opaque learner identity service and separation from direct identifiers;
- assessment evidence store, access controls and audit trail;
- affirmative consent authorization before any voice capture;
- restricted audio vault, encryption, access logging, retention and deletion execution;
- consent withdrawal and deletion propagation;
- separation of objective mastery, delivery acknowledgement, engagement and voice-coaching outcomes;
- backup, restore, incident response and retention operations.

No learner records or recordings were inspected or changed during this repository audit.

### Agent authorization

The policy schema permits public reads and proposal-only writes. It is a declarative contract, not an enforcement mechanism. A deployed gateway must authenticate agents, enforce scopes server-side, deny private runtime access by default, block direct canonical publication and record immutable audit events.

### Publication and repository controls

The GitHub rulesets endpoint exposed no configured rulesets. The branch-protection endpoint returned 403 to the connected integration, so branch protection and required review settings could not be verified. Treat repository publication controls as **UNVERIFIED**, not as configured.

### Delivery, rights and localization

Asset and localization schemas now exist. Actual YouTube/video/SaaS inventories, source rights, credits, caption/transcript quality, human localization review, release approval, withdrawal and analytics separation have not been audited end-to-end. Engagement metrics must not be treated as evidence of learning.

### Senior lesson occurrence anchor hold

The 4,771 senior lesson occurrence records have 4,771 unique grade-scoped occurrence keys. Only 340 currently resolve to SCSA code anchors. The other 4,431 explicitly carry `NOT-YET-SUPPORTED` anchor values (all Grade 11 and Grade 12 occurrences plus 35 Grade 10 occurrences). They remain preserved in the occurrence registry but cannot be treated as mapped Atom-level learning events until their anchor/source relationship is supplied and validated. Occurrence IDs remain separate from canonical Atom IDs.

## 3. Scope boundaries

- The 368 source-native Atoms remain source-native and are not packetized merely to satisfy a header requirement. The 627 structured canonical records are packetized and passed the full packet audit.
- The A11/Cambridge validator verifies structure, source-spine fidelity, exact objective-code existence, reference resolution, and declared evidence-class accounting. It does not replace expert semantic review of every pedagogical mapping.
- The repository audit does not certify external systems, private runtime deployments, commercial access controls, backups, monitoring, or platform configurations.

## 4. Release decision

**Approved:** use of the repository's validated source and canonical knowledge structures for continued controlled development, with the 30 IELTS provenance exceptions, two Year 10 identity conflicts, and 4,431 unsupported senior occurrence anchors visibly held.

**Not approved:** unrestricted publication of the entire estate, learner-data ingestion, voice capture, commercial SaaS launch, or claims of end-to-end production security.

Release can move from HOLD only after the IELTS provenance exceptions, Year 10 identity conflicts and senior occurrence anchor holds are resolved; and the private runtime, authorization, publication, rights and operational controls above are implemented and independently tested.