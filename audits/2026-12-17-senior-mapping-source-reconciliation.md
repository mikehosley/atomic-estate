# Senior Mapping — Source Reconciliation and Repair Boundary

**Date:** 17 December 2026  
**Repository baseline:** `main` at `d619d00954de5addf8edc0610900aad26902ebf9`  
**Scope:** Grade 11 and Grade 12 senior lesson-occurrence mapping  
**Evidence boundary:** Atomic Estate repository and its existing Skills Bank only

## Finding

The Grade 11–12 mapping deficit is real, but it is not safe to repair by assigning guessed parent IDs. The current repository contains 4,396 Grade 11–12 occurrence records (2,373 Grade 11; 2,023 Grade 12). All are currently unanchored in the senior occurrence registry.

The records are not empty. They preserve source-native occurrence IDs, kind, disposition, lesson address, statement, lesson title, sibling relationships and source-file labels. For example:

- Grade 11 `M1-L02:OBJ:01`: “how language and culture are interrelated and expressed”.
- Grade 11 `M1-L03:OBJ:01`: “describing the effect of register, style and tone on meaning”.
- Grade 12 `M10-L01:OBJ:01`: “explaining cultural beliefs and assumptions reflected in texts”.
- Grade 12 `M10-L03:OBJ:01`: “comparing and contrasting texts from different cultures and times, and discussing their purposes and effects”.

These are useful mapping evidence, but they do not by themselves establish every prerequisite, performance criterion, source bibliography or canonical Atom relationship.

## Source reconciliation

Both Grade 11 and Grade 12 chunk indexes declare these source catalogues:

- `pipeline/stage2-preambles/inventory--lesson-atoms--australian--senior.json`
- `pipeline/stage3-bodies/ledger--coverage--australian.json`
- `pipeline/master-run-report.json`

None of those three paths exists in the current `main` repository tree.

Individual occurrence records also cite lesson-level preamble and body paths, for example:

- `pipeline/stage2-preambles/G11/preamble--australian--grade-11--real--M1-L01.json`
- `pipeline/stage3-bodies/G11/body--australian--grade-11--real--M1-L01.json`
- `pipeline/stage2-preambles/G12/preamble--australian--grade-12--real--M10-L01.json`
- `pipeline/stage3-bodies/G12/body--australian--grade-12--real--M10-L01.json`

These individual paths are also absent from the current repository tree. Therefore the source catalogues cannot currently be re-run or independently reconciled from the repository alone. The occurrence Markdown records are the remaining in-repository evidence for those statements and lesson addresses.

## Curriculum boundary

The canonical spine README and the JSON skeleton identify 273 WA curriculum codes spanning Years 1–10 only. The JSON contains no Year 11 or Year 12 code rows. Do not fabricate WA11/WA12 code anchors or relabel Year 10 codes as senior outcomes.

This means the senior repair has two distinct tracks:

1. **Canonical skill mapping:** connect an occurrence to an existing, mature Skills Bank Atom only when the occurrence statement and the Atom's own scope demonstrate the relationship.
2. **Senior curriculum alignment:** do not claim a Year 11/12 WA spine mapping until an authoritative senior-course mapping already held in the estate is located or the missing internal mapping substrate is restored.

These tracks must not be collapsed into a guessed one-to-one crosswalk.

## Existing Skills Bank assets relevant to senior work

The current source-native Atom tree includes:

- `S16` — listening comprehension, explicitly Grade 10 and senior.
- `S17` — speech writing, explicitly Grades 11–12.
- `S18` — nonfiction reading comprehension, explicitly Grades 11–12.
- `S20` — idiom and cultural-reference inference, explicitly Grades 11–12.

The wider Deep Harvest and Grade 10 Atom collections may also support senior occurrences where their actual statements and load-bearing descriptions fit. They must be assessed individually; grade labels or title similarity are not sufficient evidence.

The current set of four senior-relevant sentence-component Atoms is not a comprehensive mapping for 4,396 occurrences. The gap cannot be closed by bulk-assigning S16–S20.

## Repair rules

1. Preserve occurrence IDs and the mature Atom/Packet identity model. A lesson occurrence is not a new canonical knowledge Atom.
2. Do not introduce a second skill-node identity or metadata model.
3. Do not change the existing Atom IDs.
4. Use the existing typed anchor convention: a curriculum code resolves against the curriculum spine; an Atom anchor resolves against the canonical Atom registry.
5. Assign an Atom anchor only where the occurrence's statement, function and the Atom's own definition/load-bearing scope support it.
6. Keep unsupported occurrences explicitly open. Do not infer a mapping from lesson title, grade, kind, disposition or sibling proximity alone.
7. Treat interchangeable texts, examples, cases, contexts and handouts as content assets. They do not create new skill identities and are not a reason to weaken the stable learning-intent mapping.
8. Reuse the current occurrence and Atom models. If a lesson needs several distinct skills, map its corresponding skill-bearing occurrences separately rather than creating a second identity layer.

## Next executable sequence

1. Recover or regenerate the missing internal Stage 2/Stage 3 catalogues from an available owned source, if that source exists outside this repository. Until then, mark the provenance limitation explicitly.
2. Build a deterministic inventory of all 4,396 Grade 11–12 occurrence statements from the existing Markdown records.
3. Inventory the full mature Atom bank and compare each occurrence against Atom statement, characteristics, load-bearing relationships and grade applicability.
4. Produce a proposed mapping ledger with evidence excerpts, exact Atom IDs, mapping rationale and a confidence/disposition field. Separate direct matches, plausible-but-review-required matches and unsupported cases.
5. Human-review the proposed ledger before writing any anchor IDs into canonical occurrence records.
6. Validate every Atom anchor against the canonical Atom registry. Keep curriculum-code validation typed and separate.
7. Report coverage by unique occurrence, unique Atom, lesson, grade, and evidence class. Do not report raw occurrence count as skill coverage.

## Current disposition

**Confirmed:** 4,396 Grade 11–12 occurrences are unanchored; their statements and lesson addresses survive in the canonical occurrence records; declared source catalogues and individual lesson preamble/body files are not present in the current repository tree; the held WA spine ends at Year 10.

**Not established:** that all 4,396 occurrences need unique Atom anchors; that all 4,396 are unsupported by the wider owned source estate; that the existing senior Skills Bank is sufficient for every occurrence; or that a valid Grade 11/12 curriculum crosswalk can be reconstructed from the current repository alone.

**Decision:** repair by evidence-led reuse of existing Atoms, not by a new identity model or bulk-generated mappings. No canonical occurrence payloads or Atom identities are changed by this reconciliation report.
