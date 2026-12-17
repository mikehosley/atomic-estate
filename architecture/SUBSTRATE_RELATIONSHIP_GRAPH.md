# Typed Substrate Relationship Graph

**Status:** Deterministic graph contract and builder implemented; generated index is CI-owned.  
**Schema:** `canonical/schemas/substrate-relationship-graph.schema.json`  
**Builder:** `scripts/validation/rebuild_substrate_relationship_graph.py`  
**Generated index:** `index/substrate-relationship-graph-2026-12-17.json`

## Purpose

The estate already has canonical Atom records, typed lesson occurrences, framework descriptors, source files, crosswalks and ASB-PACKET-1 metadata. This graph adds the missing evidence-carrying relationship layer without changing any of those identity systems.

It composes the existing substrate. It does not replace the Atom registry, lesson occurrence registry, packet contract or curriculum crosswalks.

## Separate identities; connected relationships

| Object | Identity source | Meaning |
|---|---|---|
| Atom | Existing Atom address registry | Reusable knowledge unit |
| Lesson occurrence | Existing grade-scoped occurrence key | A specific instructional occurrence |
| Lesson instance | Grade + semester + lesson address | Where an occurrence is taught |
| Framework standard | Framework + version + exact code | Published curriculum descriptor |
| Source document | Repository path | Provenance and evidence |

No new Atom IDs are minted. Lesson keys, framework codes, source paths and graph edge IDs are not Atom identities.

## Relationships materialized

- Every senior lesson occurrence is connected to its source-backed grade/semester/lesson instance.
- Resolved SCSA code anchors connect to exact SCSA spine descriptors.
- Lesson occurrences connect to canonical Atoms only when a typed Atom anchor resolves in the Atom registry.
- Structured Cambridge K–6 Atom records connect through their declared objective code.
- A11 crosswalk relationships preserve verified, partial and nearest-only distinctions. Nearest-only is explicitly not coverage.
- ASB-PACKET-1 prerequisites and remedial, reinforcement and advancement routes become typed edges.
- Atom and lesson occurrence records connect to their source documents.
- Explicitly absent anchors (`anchor_type: none`) are recorded as `ANCHOR_NOT_DECLARED`, a source-verified absence rather than an unresolved relationship. `NOT-YET-SUPPORTED` anchors and missing declared targets remain explicit OPEN edges with null targets and retained unresolved reference strings.

## No forced completeness

An OPEN edge is not automatically an error. It records a known source object, typed relationship, evidence, and unresolved target without fabricating a target node. Explicit absence is different: `ANCHOR_NOT_DECLARED` records that the source intentionally supplies no anchor, and is not counted as an open relationship.

Lesson placement is independent of curriculum alignment. An occurrence can be correctly located in a grade, semester and lesson while its Atom or standard anchor remains open. These dimensions must never be collapsed into one completeness score.

A nearest Cambridge objective is not a coverage claim. Only explicit verified or partial crosswalk relationships receive those relation types.

## Deterministic build and acceptance checks

The builder consumes the canonical Atom and senior occurrence registries, SCSA spine, Cambridge 0058 objective base, A11 crosswalk and ASB-PACKET-1 metadata. It checks source registries, verifies resolved targets, checks evidence paths, validates the graph against Draft 2020-12 JSON Schema, checks non-null endpoints, and permits null targets only for explicitly OPEN unresolved relationships.

GitHub Actions rebuilds the graph after the canonical registries are refreshed, commits it with the other indexes, and uploads it as an audit artifact.

## Deliberate limits

The graph does not infer prerequisites from teaching order, infer equivalence from similar wording, or relocate lesson content. It records only source-declared relationships and source-backed placement. Supplemental placement, movement, supersession and release decisions still require their own evidence and disposition records.
