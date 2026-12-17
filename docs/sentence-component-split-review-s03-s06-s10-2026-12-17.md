# S03 / S06 / S10 Split Review — 17 December 2026

**Status:** PRELIMINARY STRUCTURAL REVIEW; NO DECOMPOSITION OR RIGHTS CLEARANCE
**Branch:** `product/atomic-masterclass-draft-v1`
**Reviewed branch head:** `b1d07468a5a3a0eb2013d6c920765e4f0e6eb60d`
**Scope:** Three Grade 10 SENTENCE-COMPONENTS records, each recorded as `written-artefact`, `mode_basis: RECORDED`, `FUSED-EXEMPLAR`.

## 1. Non-negotiable preservation

The source records were fetched from the feature branch and their returned Git blob SHA-1 values match the existing quarantine manifest and disposition ledger:

| Source ID | Source path | Git blob SHA-1 |
|---|---|---|
| S03 | `atoms/grade-10/sentence-components/atom--grade-10--sentence-components--fused-exemplar--s03.md` | `5ea584d3c54cf85613516a32f1437bc1f0b38582` |
| S06 | `atoms/grade-10/sentence-components/atom--grade-10--sentence-components--fused-exemplar--s06.md` | `322823554870f6e488a43e75c33710dc101d0763` |
| S10 | `atoms/grade-10/sentence-components/atom--grade-10--sentence-components--fused-exemplar--s10.md` | `0b1a6b5b9a6525a6b39965aa0ccf387d529d512b` |

No source Atom, manifest entry, index, or assembly code was changed in this review. Original IDs remain quarantined. No replacement Atom IDs or exemplar objects have been minted.

## 2. Candidate core-skill statements

These are extraction candidates paraphrased from the immutable source statements, not approved replacement records. The source statements remain authoritative until the full component and assessment evidence is reconciled.

### S03 — Verbatim quote embedding

**Candidate core:** Integrate a short, exact quotation fragment into an original grammatical sentence using a lead-in that preserves grammatical continuity; do not substitute a detached whole-sentence quotation for the writer's own sentence.

**Separable structural content:** Quote-fragment selection; grammatical integration; lead-in construction; sentence-level grammaticality check.

**Held content that must not be silently discarded:** The source describes a programme-defined 4–8-word rule and a forward lane requiring two verified lines from a held Australian set text (the source points to pages 9 and 31). The exact lines, work title, edition, page locators, rights basis, and the complete remedial/reinforcement/forward tasks were not present in the fetched Atom record.

**Assessment caution:** The source identifies composed written sentences holding quotations as the evidence and records diagnostic code ERR-QT. Any replacement probe must test both accurate quotation and grammatical integration; a generic paraphrase task would not be equivalent.

### S06 — Rhetorical appeals and audience positioning

**Candidate core:** Explain in writing how a rhetorical appeal or device positions an audience, using a causal explanation; compare the effect on two differently positioned audiences.

**Separable structural content:** Identify appeal/device; select a fitting modal verb; state the audience shift; justify the causal link; contrast audience positions.

**Held content that must not be silently discarded:** The source identifies a worked repair built around an Australian political speaker and an Australian political figure's legacy. It says the drill speakers are invented and separable. Exact speech/source citation, transcript or recording locator, date, author/speaker rights status, and complete task-level content were not present in the fetched Atom record.

**Assessment caution:** A replacement must assess audience positioning and causal reasoning, not mere naming of ethos/pathos/logos or modal-verb completion. The two-audience comparison is part of the recorded skill statement.

### S10 — Comparative synthesis connectors

**Candidate core:** Use precise comparative connectors to integrate two texts and perspectives into one synthesised argument rather than presenting two separate summaries.

**Separable structural content:** Accurate connector choice; explicit relationship between texts; synthesis of cross-genre evidence; coherent single argumentative claim.

**Held content that must not be silently discarded:** The source names a held pairing of the Kirrali prose text and an Archie Roach song. It does not give the exact prose title/edition, song recording or lyric edition, author/publisher/rights holders, track/version, page/time locators, or permissions. The source says a new locale must re-render the pairing.

**Assessment caution:** The replacement must demonstrate synthesis across two sources and genres. Merely inserting connectors into unrelated sentences would not establish the stated outcome.

## 3. Rights and provenance status

No rights determination can be made from the current Atom records or catalogue excerpts.

| Candidate exemplar | Provenance currently visible | Rights status | Decision |
|---|---|---|---|
| S03 two set-text lines | Held Australian set text; source points to pp. 9 and 31, but no title/edition or quoted lines in Atom record | `NOT_ASSESSED` | Do not copy or publish lines; obtain source and rights evidence |
| S06 political worked repair | Australian political speaker / figure's legacy; no exact speech citation in Atom record | `NOT_ASSESSED` | Do not reproduce source text; obtain exact citation and rights review |
| S10 prose/song pairing | Kirrali prose work + Archie Roach song; no exact editions/recording locators in Atom record | `NOT_ASSESSED` | Do not reproduce prose or lyrics; obtain exact source and rights review |

A source being publicly accessible, famous, educationally useful, or previously included in a manuscript does not establish permission to reproduce it. A citation alone is not a rights grant. Any exemplar object must record the actual rights basis (for example, permission/license, public-domain determination, or a reviewed limited-use basis), not a guessed label.

## 4. Missing evidence before object creation

1. Retrieve the complete component source files named by the Atom records:
   - `S03-verbatim-quote-embedding.md`
   - `S06-rhetorical-appeals-audience-positioning.md`
   - `S10-comparative-synthesis-connectors.md`
2. Retrieve the held set-text / political-rhetoric / prose-and-song sources and identify exact editions, authors, publishers or rights holders, publication dates, and stable locators.
3. Recover the complete remedial, reinforcement, and forward lane tasks and their teacher/student directions. The Atom summaries do not contain enough detail to reconstruct those lanes faithfully.
4. Retrieve the actual assessment probes or marking criteria and confirm they test the stated written-artefact outcomes.
5. Determine whether the 4–8-word rule is a programme-authored rule and preserve that provenance separately from the rights status of quoted source material.
6. Review the proposed object schema and validator requirements before creating any linked exemplar objects.

## 5. Proposed linked-object contract (not yet instantiated)

A future exemplar object should include, at minimum:

- stable unique `exemplar_id`;
- `exemplar_of` with the unchanged source Atom ID and parent container ID;
- `source_work_title`, `creator`, `publisher_or_rightsholder`, and edition/version;
- exact page, paragraph, track, or time locator;
- content or a source pointer, with reproduction limits respected;
- `rights_status` using a controlled vocabulary, including `NOT_ASSESSED` and `PERMISSION_REQUIRED`;
- `rights_evidence` (license/permission/public-domain determination/review record) and reviewer/date;
- locale and intended teaching context;
- target atom ID and intended lane/use;
- source provenance and content hash where a local excerpt is lawfully retained.

An object with `NOT_ASSESSED`, missing locator, or missing parent relationship must fail closed for classroom packet assembly. The object may be catalogued as a research lead, but not treated as a cleared teaching exemplar.

## 6. Current disposition

- S03, S06, S10 source files: **unchanged**.
- Quarantine manifest: **unchanged**; all three remain `QUARANTINED`.
- Active eligible pool: **unchanged**.
- New core Atom records: **not created**.
- New exemplar objects or links: **not created**.
- Assembly/index rebuild: **not run**.
- Rights clearance: **not established**.

**Review conclusion:** The structural separation hypothesis is credible for all three records, but the available repository evidence is not sufficient to complete a faithful split. The correct next step is source recovery and lane/probe reconciliation, not manufacturing replacement records from summary statements. This review is not a classroom-release approval.
