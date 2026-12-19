# Senior Atom Bank Reconciliation — Evidence Report

**Date:** 17 December 2026  
**Branch:** `audit/senior-bank-reconciliation-2026-12-17`  
**Base:** `main` at `d619d00954de5addf8edc0610900aad26902ebf9`  
**Status:** Evidence inventory and discrepancy report; no mappings changed.

## Executive result

The senior mapping problem is real, but the previous explanation was incomplete. The repository does contain a mature senior Atom bank. The earlier reconciliation failed to inventory it.

The canonical Atom address registry contains 1,022 unique Atom identities. Of these, **75 are senior-scoped** under the registry's own level metadata:

- 40 `DH01–DH40` Deep Harvest records (including records whose level is Senior);
- 30 `INT-IELTS-*` senior-examination records;
- 5 sentence-component records: `S16`, `S17`, `S18`, `S20`, `S21`.

The 75 are not new identities and must not be recreated. Their canonical source paths are already recorded in `index/atom-address-registry-2026-12-17.json`. The five sentence-component records and the Deep Harvest records have explicit senior instructional statements and load-bearing relationships. This is a substantial source of mapping evidence that must be used.

**No Grade 11 or Grade 12 occurrence-to-Atom mappings were written in this pass.** A bank-level relationship is not proof that a particular lesson occurrence instantiates that Atom. Assigning IDs based on grade, topic similarity or a broad keyword match would manufacture confidence.

## Verified population counts

Sources:
- `canonical/scsa_g10_12/g11/index--g11-chunk.json`
- `canonical/scsa_g10_12/g12/index--g12-chunk.json`
- `index/senior-lesson-occurrence-registry-2026-12-17.json`
- `index/atom-address-registry-2026-12-17.json`

| Population | Grade 11 | Grade 12 | Combined |
|---|---:|---:|---:|
| Source inventory occurrences (`occurrences_in`) | 2,820 | 2,359 | 5,179 |
| Materialized occurrence records (`records_produced`) | 2,373 | 2,023 | 4,396 |
| Filed-as-fat items not materialized as individual records | 447 | 336 | 783 |
| Materialized records with supported anchor IDs | 0 | 0 | 0 |
| Materialized records with explicit unsupported anchors | 2,373 | 2,023 | 4,396 |

The global occurrence registry contains 4,771 records: Grade 10 = 375, Grade 11 = 2,373, Grade 12 = 2,023. It reports 340 resolved code anchors and 4,431 explicit unsupported anchors. The 4,396 senior records are the Grade 11–12 subset of those 4,431 exceptions; the remaining 35 are Grade 10 exceptions.

Important distinction: the 783 filed-as-fat entries are counted in the grade chunk source inventory but are not individual materialized occurrence records in the global registry. They must not be silently counted as mapped or treated as if individual Markdown records exist.

Both grade chunk indexes report zero cross-chunk couplers. Their `not_yet_supported_fields` include separation verdicts, load-bearing dependencies, per-occurrence bibliography and characteristics beyond kind/statement.

## What the mature bank actually contributes

### Canonical senior Atom identities

The Atom registry marks these records as `source_native_markdown` and `CANONICAL`. Representative verified identities:

| Atom | Canonical scope | What its statement covers |
|---|---|---|
| S16 | Grade 10 and senior | Single-hearing listening comprehension and evidence capture |
| S17 | Grades 11–12 | Planning and composing a persuasive speech |
| S18 | Grades 11–12 | Evidence-bound nonfiction comprehension and inference |
| S20 | Grades 11–12 | Contextual inference of idioms and cultural references |
| S21 | Year 12 | Source-based investigation, synthesis and citation |
| DH05–DH09 | Senior | Unity, mass, coherence, paragraph construction and sentence management |
| DH10–DH14 | Senior | Invention, argument, theme, brief and forensic forms |
| DH16 | Senior | Rhetorical analysis |
| DH17–DH20 | Senior | Parsing, sentence analysis, clause dependence and functional grammar |
| DH21–DH27 | Senior | Usage and style |
| DH34–DH36 | Senior | Dictionary method, etymology and evidence-based lexical work |
| DH37–DH40 | Senior | Senior reading/composition support, schoolroom bridge and revision |
| INT-IELTS-* | senior-examination | Examination-specific listening, reading, speaking, writing and exam skills |

This is an inventory of potential instructional relationships, not a claim that all 75 are applicable to every SCSA lesson or that IELTS-specific skills are SCSA standards.

### Explicit relationships already encoded in the bank

The source-native Atom text itself provides cross-bank wiring:

- S17 names DH11, DH13, DH14 and DH26 as supporting argument/speech relationships.
- S18 names DH05, DH07, DH08 and DH16 as supporting unity, coherence, paragraph craft and rhetorical analysis.
- S20 names DH27 as a flank authority for idiom decisions.
- S21 names DH10 as the invention/source-finding relationship.

These are **verified Atom-to-Atom relationships** because they are explicitly stated in the canonical Atom records. They are not automatically occurrence mappings. They can inform an occurrence mapping only where the occurrence's own instructional statement and lesson evidence substantiate the connection.

## Direct record inspection: why a title match is not enough

Two individual occurrence records were inspected.

### Grade 11 — M1-L01

File: `canonical/scsa_g10_12/g11/records/lesson-M1-L01/atom--grade-11--lesson-m1-l01--obj--carried-in-rewrite--m1-l01-obj-01.md`

- Occurrence: `M1-L01:OBJ:01`
- Lesson: Module Opening & Diagnostic Baseline
- Statement: “how language and culture are interrelated and expressed”
- Anchor type: `none`
- Anchor ID: `NOT-YET-SUPPORTED`
- The record points to a Stage 2 preamble JSON and Stage 3 body JSON path, but those referenced files are not present in the current `main` tree.

The statement is not equivalent to S20's narrower four-step inference procedure for idioms/cultural references. Assigning S20 because both mention culture would be a false positive.

### Grade 12 — M10-L01

File: `canonical/scsa_g10_12/g12/records/lesson-M10-L01/atom--grade-12--lesson-m10-l01--obj--carried-in-rewrite--m10-l01-obj-01.md`

- Occurrence: `M10-L01:OBJ:01`
- Lesson: Representation: Whose Voice, Whose Absence
- Statement: “explaining cultural beliefs and assumptions reflected in texts”
- Anchor type: `none`
- Anchor ID: `NOT-YET-SUPPORTED`
- The record points to a Stage 2 preamble JSON and Stage 3 body JSON path, but those referenced files are not present in the current `main` tree.

S20 is not a safe match on this evidence alone. Interpreting cultural beliefs in texts is broader than recovering idioms or cultural references by contextual substitution. It may involve representation, perspective and textual analysis. The correct disposition is **unmapped pending lesson-level evidence**, not S20.

## Source-path integrity

The G11 and G12 chunk indexes identify these source catalogues:

- `pipeline/stage2-preambles/inventory--lesson-atoms--australian--senior.json`
- `pipeline/stage3-bodies/ledger--coverage--australian.json`
- `pipeline/master-run-report.json`

The first two declared source paths are absent from the current `main` tree. Individual occurrence Markdown records retain preamble/body path strings, but the referenced per-lesson JSON files are also absent from the current tree. The occurrence Markdown therefore preserves useful statement and address evidence, but not the complete lesson payload required for confident semantic adjudication.

The G11 and G12 chunk JSON files are present and self-contained as occurrence inventories. They report 2,373 and 2,023 materialized records respectively, but every record's `anchor_id` is null. The source catalogue references do not supply a recoverable mapping inside these chunk records.

## Correct repair protocol

1. **Freeze identity.** Preserve all existing Atom IDs and all occurrence IDs. Do not create duplicate skills or turn lesson occurrences into canonical skill identities.
2. **Build the candidate set from the registry.** Use the 75 senior-scoped Atom records as the candidate corpus; include adjacent grade-level Atoms only when the evidence supports cross-grade reuse. Exclude IELTS-specific Atoms from SCSA mapping unless the lesson evidence actually concerns the examination skill.
3. **Read the complete occurrence statement and its lesson context.** The lesson title alone is not sufficient. The kind (OBJ, STD, TASK, CRIT, CAPA, CAPC or TEXT) is not a skill definition.
4. **Use Atom statement, characteristics, performance evidence and load-bearing relationships.** A match must be about the same instructional performance or a defensible component of it—not merely shared vocabulary.
5. **Record relation type and evidence.** Distinguish exact/strong instructional alignment, supporting prerequisite, related context and no match. Do not conflate these.
6. **Allow multiple relationships.** An occurrence may legitimately relate to multiple existing Atoms; content choices and examples remain interchangeable and do not define skill identity.
7. **Keep curriculum anchors separate.** A WA curriculum code must resolve against an authoritative senior WA spine. The current repository spine documents Years 1–10 only. Do not manufacture Year 11/12 codes.
8. **Handle the 783 filed-as-fat items explicitly.** Determine whether each is a grouped task/container or a set of omitted occurrences before attempting to atomize or map it.
9. **Restore or formally retire missing source references.** Recover the Stage 2/Stage 3 catalogues and lesson payloads from an authoritative internal source if available; otherwise mark the evidence loss and do not imply full source verification.
10. **Validate before promotion.** Every proposed mapping must be independently reviewable and resolvable to an existing canonical Atom ID. Candidate generation alone never writes `anchor_id`.

## Current disposition

| Finding | Status |
|---|---|
| 4,396 materialized G11/G12 records have no Atom or code anchor | CONFIRMED |
| 783 additional source inventory items are filed-as-fat and not individually materialized | CONFIRMED |
| Mature senior Atom bank exists and is registered | CONFIRMED |
| At least some senior Atom-to-Atom relationships are explicitly wired | CONFIRMED |
| Specific occurrence-to-Atom mappings can be assigned from the two inspected examples | NOT SUPPORTED |
| Complete senior WA curriculum spine exists in this repository | NOT SUPPORTED |
| Original Stage 2/Stage 3 source catalogues and per-lesson JSON payloads are present on main | NOT FOUND |
| Senior occurrence mapping repair is complete | FALSE |

## Bottom line

The missing work is not the creation of a new senior skill model. It is the evidence-backed connection of existing senior lesson occurrences to the existing 75 senior-scoped canonical Atoms, plus the separate recovery or resolution of the senior curriculum-code layer and the 783 filed-as-fat inventory items.

This report corrects the prior audit's incomplete bank inventory. It does not claim that a mapping repair has been completed. No canonical Atom, occurrence, anchor or curriculum record was modified.
