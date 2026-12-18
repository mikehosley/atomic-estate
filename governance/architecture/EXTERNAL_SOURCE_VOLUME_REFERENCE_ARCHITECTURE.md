# External Source-Volume Reference Architecture
Version: 0.1.0
Date: 2026-12-18
Status: PROPOSED — reconciliation branch only

## 1. Purpose
Atomic Taxonomy must use a broad external knowledge landscape without ingesting every source volume into its own repositories or substrate. External works, editions, volumes, collections, catalogues, and precise source locations are first-class reference objects.

A source may be discovered, catalogued, consulted, cited, mapped to Atoms, or used to guide architecture while its contents remain outside Atomic Estate. **Reference is not ingestion, possession, endorsement, permission, or publication clearance.**

## 2. Source object hierarchy
Keep these identities distinct:
- **Source work** — intellectual work independent of a particular edition.
- **Source edition** — a specific edition, revision, translation, or publication manifestation.
- **Source volume** — a physical or digital volume within an edition or multi-volume work.
- **Collection** — a bounded collection or institutional/library holding that may contain many works and editions.
- **Catalogue record** — an external descriptive record, authority record, catalogue entry, or discovery lead.
- **Source locator** — a precise pointer into a source: page, chapter, section, item, figure, table, paragraph, timestamp, or stable external URL.
- **Source capture / substrate** — a source object or permitted portion actually acquired and preserved with integrity and provenance evidence.
- **Atom** — Atomic Taxonomy's independently governed knowledge/instruction object, which may relate to one or more external source objects without copying them.

A record may describe one of these object classes; do not collapse work, edition, volume, collection, catalogue record, and acquired file into one identity.

## 3. Reference-only operating mode
External sources may be registered with `reference_only` or other non-ingested states. The registry records bibliographic metadata, legacy attribution references, discovery provenance, access and availability observations, source locators, relationships to Atomic Taxonomy objects, and rights evidence.

Do not store source body text, scans, OCR, audio, or video in a reference-only record. A locator and a short factual bibliographic description are metadata, not a copy of the source. Any later capture is a separate acquisition event and separate Asset/Substrate record.

Recommended acquisition states:
- `discovery_lead`
- `identified`
- `located`
- `reference_only`
- `access_verified`
- `acquisition_pending`
- `acquired`
- `rights_review`
- `rights_cleared_for_declared_use`
- `restricted`
- `unavailable`
- `superseded`

State describes evidence and workflow, not permission. `rights_cleared_for_declared_use` must name the declared use and evidence; it is not universal clearance.

## 4. Legacy author-attribution code integration
The historical author-attribution coding system is retained as a legacy authority/reference system. Preserve the exact code string, original namespace/system label if known, source codebook/version if known, and raw source evidence. Until the original codebook and assignment rules are recovered, treat the code as opaque:
- do not parse, normalize, regenerate, or infer semantics;
- do not assume the code uniquely identifies a person, work, edition, or volume;
- do not use it as an Atomic Taxonomy ID;
- do not silently merge two records sharing a code;
- allow one source record to carry multiple legacy attribution references and one legacy reference to be associated with multiple source records, pending verified cardinality rules.

The resolver is read-only until code semantics and collision behavior are verified. Any future crosswalk must preserve the raw code and record its evidence, method, confidence, and reviewer.

## 5. Attribution, provenance, and rights are separate
Record independently:
1. **Attribution** — who is credited as author, editor, translator, compiler, illustrator, institution, or other contributor, and the evidence for the assertion.
2. **Source provenance** — where the record was discovered and how the source was identified or consulted.
3. **Rights** — copyright/rights holder, license, public-domain basis, jurisdiction, permitted use, restrictions, and evidence.
4. **Atomic derivation** — which Atomic Taxonomy objects were informed by, mapped to, quoted from, adapted from, or independently authored in relation to the source.

A bibliographic author is not automatically the rights holder. A rights status is not proof of attribution. An Atom-to-source relationship does not imply that the Atom reproduces source expression.

## 6. Atom and snippet relationships
Use typed, directional relationships such as `informed_by`, `benchmarked_against`, `aligned_to`, `cites`, `quotes`, `adapted_from`, `translated_from`, `derived_from`, `contrasts_with`, and `supersedes_source_interpretation`.

Each relationship must identify its subject and object types, relationship type, evidence/locator, and (where applicable) transformation or independent-authorship note. Do not imply that every relationship is a derivative-work relationship.

Snippets may carry source locators and attribution assertions at finer granularity than an Atom. A snippet's source locator must resolve to the source record and, when possible, the relevant edition/volume.

## 7. Discovery graph and compounding acquisition
A source search should capture more than the immediate selected title. Record discovery leads to related editions, multi-volume sets, series, collections, institutional repositories, library catalogues, authority files, metadata feeds, APIs, digitization projects, and subject holdings. Link each lead to the record and search event that surfaced it.

This turns acquisition into a compounding discovery graph: each source can expose further collections and works. Rank leads by subject relevance, source authority, coverage, metadata quality, access, rights feasibility, and acquisition cost. Keep rank rationale and evidence; do not convert a lead into a verified holding without inspection.

## 8. Required controls
- Stable typed IDs; no cross-type ID reuse.
- Exact preservation of legacy author codes.
- Explicit work/edition/volume/collection distinctions.
- Bibliographic assertions with evidence and confidence.
- Source locators scoped to the correct edition/volume.
- Separate access, acquisition, attribution, provenance, and rights states.
- No source-body ingestion in reference-only records.
- No inference that access equals permission or that a hash equals rights.
- Append-only discovery/acquisition events and auditable state changes.
- Duplicate/collision review before record merge.
- External URLs treated as locators, not permanent identity.
- Preserve source metadata even if a URL, catalogue entry, or file becomes unavailable.

## 9. Implementation sequence
1. Register external source works/editions/volumes and legacy attribution references without ingesting source bodies.
2. Recover and snapshot the historical codebook and representative records.
3. Build a read-only legacy-code resolver and collision report.
4. Build source-locator and Atom/source relationship validation.
5. Import existing source manifests as leads only; do not promote reported assets to acquired/verified.
6. Add discovery-graph harvesting for catalogues, collections, APIs, repositories, and related holdings.
7. Add acquisition adapters that create Asset/Substrate records only after actual acquisition and integrity verification.
8. Run shadow validation before any production integration.

## 10. Non-claims
This document defines a proposed target architecture. It does not claim that the external source registry is populated, that legacy codes have been decoded, that external source holdings have been verified, or that rights have been cleared.
