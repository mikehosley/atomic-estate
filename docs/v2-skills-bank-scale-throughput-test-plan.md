# V2 Skills Bank Scale and Throughput Test Plan

**Status:** Design plan — not yet executed  
**Branch:** `v2-governance-mapping`  
**Authority:** Existing Skills Bank records and the standing `ASB-PACKET-1` / `ASB-DELIVERY-1` specifications  
**Purpose:** Establish whether the current atomic Skills Bank content, labelling, packaging and delivery model can operate accurately and efficiently at estate scale.

---

## 1. Governing principle

The test measures useful, correct throughput — not raw processing speed alone.

A pipeline that processes many atoms per second but drops records, changes meaning, mislabels curriculum coverage, breaks couplers, loses provenance, or confuses delivery with attainment has failed.

The test is non-destructive. It must not rewrite source records, renumber atoms, repair pointers, promote unverified labels, or introduce learner data into the public repository.

## 2. Measured baseline

The recursive repository tree on this branch is complete (`truncated=false`).

| Measure | Observed baseline |
|---|---:|
| Individual canonical Cambridge Skills Bank JSON files | 627 |
| Canonical families | 13 |
| Dated tranche-package files | 13 |
| Unique atom records represented in those packages | 470 |
| Individual atom files not represented in those package snapshots | 157 |

The 470 packaged IDs each have a corresponding individual atom file. The 157 unrepresented records are not presumed defective or obsolete. Their provenance, status and intended package/version must be established before any package update.

The test must retain these as distinct denominators:
- individual canonical stock;
- package snapshot stock;
- eligible/verified stock;
- records excluded or held with a reason.

Do not report a single total that conceals these distinctions.

## 3. Scope of the test

### A. Content integrity

For every in-scope atom, test:

1. Native `atom_id` uniqueness and format.
2. Required content fields and type constraints.
3. Family and linguistic container classification.
4. Definition/source citation and verification metadata.
5. Packet header presence and conformance.
6. Substance checksum reproducibility.
7. Prerequisite and routing-pointer resolution.
8. No silent content change between individual record and package representation.

The atom's canonical ID is the key. Filename, title, family label, stage, package position and ordinal are not substitutes for identity.

### B. Labelling integrity

Treat labels as typed claims, not interchangeable strings. At minimum distinguish:

- **Authority labels:** official framework, framework version, objective code and verified coverage.
- **Bank labels:** canonical family, linguistic container type and native atom classification.
- **Pedagogical labels:** instructional function, prerequisite role, remedial/reinforcement/advancement role and intended teaching use.
- **Delivery labels:** programme, block, cohort/context and delivery state.
- **Operational labels:** priority class, review-by date, verification status and hold/exclusion reason.

For each label, record:
- value;
- label type/namespace;
- source or authority;
- evidence/provenance;
- verification state;
- version/date where applicable.

Measure missing labels, invalid values, unsupported claims, conflicting labels, and labels that cannot be traced to their authority. Never infer an official curriculum label from a house family name.

### C. Packaging and reassembly

Test whether:
- package membership resolves to canonical individual records;
- package copies are content-equivalent to their governing individual files;
- sequence can be reconstructed from packet headers rather than file arrival order;
- prerequisite and routing relationships remain intact;
- package generation preserves declared order and does not alphabetise ordered content;
- excluded, held, superseded and supplemental records remain explicitly distinguishable.

The individual canonical record governs on divergence, consistent with the cross-tier key map. A divergence is reported and filed; it is not silently repaired.

### D. Delivery state

Use synthetic test fixtures only. No real learner identifiers, names, work or evidence enter this public test.

Exercise the `ASB-DELIVERY-1` state transitions:
- initial presentation → `DELIVERED`;
- evidence received → `ACKNOWLEDGED`;
- acknowledgement window lapse → `RETRANSMIT_QUEUED`;
- re-delivery → `DELIVERED` with incremented attempts;
- fireback → `RETRANSMIT_QUEUED`.

Verify append-only history, valid transitions, block-to-atom resolution, attempt counts and opaque evidence references. Confirm that acknowledgement is not interpreted as mastery and that attainment remains a separate axis.

## 4. Test stages and batch sizes

Run in increasing scale. Each stage must pass correctness gates before the next stage is accepted.

| Stage | Scope | Purpose |
|---|---|---|
| 0 — Contract check | Specifications, schemas, validators | Identify spec/schema/implementation mismatches before throughput claims |
| 1 — Representative pilot | At least 2 atoms per family, including edge cases | Validate adapters and measurement method |
| 2 — Family batches | Each of 13 families independently | Detect family-specific failures and skew |
| 3 — Package batches | All 13 package snapshots / 470 unique atoms | Measure package validation, equivalence and reassembly |
| 4 — Full canonical stock | All 627 individual atom files | Measure full-stock integrity and processing throughput |
| 5 — Delivery simulation | Synthetic blocks and event sequences | Measure delivery queue and transition correctness |
| 6 — Repeatability | Same inputs and configuration, repeated runs | Confirm deterministic outputs and stable hashes |

For performance comparisons, record actual batch sizes and elapsed time. Suggested reporting checkpoints are 50, 100, 250, 470 and 627 records where the stage's scope permits. Do not pad a batch or count skipped records as processed.

## 5. Metrics

Report raw counts and rates, not just pass percentages.

### Throughput
- records discovered per second;
- records parsed per second;
- records validated per second;
- package records compared per second;
- delivery events processed per second;
- total elapsed time by stage and family.

### Correctness
- unique-ID rate;
- schema pass/fail count;
- packet-header conformance count;
- checksum pass/fail count;
- unresolved prerequisite/routing pointer count;
- package-to-individual equivalence pass/fail count;
- sequence/reassembly pass/fail count;
- label coverage and label provenance pass rate;
- invalid transition count;
- dropped, duplicated or unaccounted-for record/event count.

### Operational quality
- peak memory and resource use, if measurable by the eventual runner;
- deterministic repeat-run agreement;
- error and warning counts by family;
- held/excluded records with explicit reasons;
- processing failures recoverable without changing source data.

A report must state the runner, environment, commit SHA, test version, start/end time, input manifest/hash, and exact denominator for every rate.

## 6. Mandatory preflight: schema/spec/implementation alignment

The first gate is not a speed test. It is a contract-alignment check.

Initial repository inspection identifies matters that must be reconciled or explicitly recorded before implementation:

1. The packet specification describes fields including `verification.verified_by`, `rests_on.doctrine`, and sequence routing pointers. The inspected JSON Schema does not currently require or fully describe all of these fields.
2. The inspected atom schema lists core atom fields as required but does not list `packet_header` in the top-level required array, despite the schema description saying every canonical atom carries it.
3. The delivery schema documents an implementation path at `ingestion/living_file.py`, but that path was not present in the inspected public repository tree. The schema is evidence of a contract, not proof that the implementation is available or executable here.
4. The cross-tier key map labels package-to-individual equivalence checking as planned, not an already implemented automated check.
5. The repository's 627 individual records and 470 package records have different coverage. The 157-record difference needs a provenance/status disposition before package completeness can be judged.

These are preflight findings, not automatic defects in the source atoms. The test must distinguish a missing implementation, an underspecified schema, an invalid record and an unresolved governance decision.

## 7. Acceptance gates

A stage passes only when all of the following hold:

- every input record is accounted for as processed, held, excluded or failed;
- no duplicate or missing native identity is silently accepted;
- no source record is modified;
- no package divergence is silently overwritten;
- every reported label has a type and traceable provenance;
- official curriculum coverage is supported by the relevant framework authority and version;
- ordering and coupler relationships are preserved;
- delivery transitions conform to the state machine;
- delivery acknowledgement is not conflated with attainment;
- repeated runs produce the same results for identical inputs and configuration.

A zero-error result is not claimed until the full denominator has been processed and the run evidence is retained.

## 8. Safety and non-goals

This plan does not authorize:
- changes to `main`;
- bulk migration, renumbering, rewriting or auto-repair;
- deletion or automatic exclusion of the 157 unrepresented records;
- changes to official curriculum source material;
- learner-level delivery or assessment using real student data;
- publication of private Knowledge Bank material;
- claims that an absent pipeline script has been executed.

All validators and test adapters must be read-only against source records. Test outputs belong in a separate report/artifact location and must identify the exact source commit.

## 9. Immediate next work

1. Complete the representative audit of native atom families and packet-header variants.
2. Inspect the 157 unrepresented records by family and identify their status/provenance without modifying them.
3. Reconcile the packet specification, JSON Schema and actual record population.
4. Confirm which validation and delivery implementations are actually present and executable in the branch.
5. Define the machine-readable test report and input manifest.
6. Only then implement a read-only pilot runner, test it on a small representative batch, and expand to all 627 records.

**Current execution status:** Plan authored from repository inspection. No throughput benchmark, full validation run, delivery simulation or migration has yet been executed.
