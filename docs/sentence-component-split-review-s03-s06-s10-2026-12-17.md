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


---

## 7. Source-recovery addendum — mailbox evidence located (17 December 2026)

The earlier review's missing-material list is superseded in part by recovered dated source copies. Gmail contains the complete five-part AFIS Skills Bank Master re-cut dated 25 November 2026. The relevant skill sections are present in:
- **S03:** Skills Bank Master, chunk 1 of 5.
- **S06:** Skills Bank Master, chunk 2 of 5.
- **S10:** Skills Bank Master, chunk 3 of 5.

Each section contains a skill definition, diagnostic trigger, instructional rule, worked repair, three-tier drill sequence (remedial / reinforcement / forward), learner directions, self-checks and loop wiring. Thus the complete lane tasks and tiered practice are recoverable for all three skills from the dated email exports. This changes the blocker from “not found” to “canonicality, source reconciliation and rights verification.”

### S03 — recovered content and qualification

The Master provides the 4–8 exact-word rule, grammatical integration, and all three tiers. Its forward tier uses two lines attributed to the held Kirrali set text, with page locators 9 and 31. The 25 November email thread also contains a separate S03 workbook production draft, explicitly marked “not yet placed in the workbook,” plus a correction fixing an ungrammatical reinforcement frame and normalising a loop-wiring label. The publisher's subsequent instruction says the existing S.1–S.12 tiered sets are already in the Master and that the separate Drills workbook was not supplied because its tiered sets duplicate the Master. Therefore:
- the Master section is the dated source copy for the existing tiered set;
- the separate email S03 draft is an alternative production draft, not proof of workbook placement or acceptance;
- the correction applies to that email draft, not automatically to the Master;
- the exact Kirrali work title, edition and rights basis still need verification.

### S06 — recovered content and qualification

The Master provides the skill definition, diagnostic, device-to-audience causal frame, worked examples and all three tiers. Its drill prompts use invented speakers and scenarios. The definition-level worked repair refers to Pearson's speech to Whitlam and historical legislative reforms, but the exact speech citation, transcript/recording, date and rights basis are not established by the recovered section. The recovered content is sufficient to reconstruct the intended instructional progression; it does not clear the named historical speech as a reproducible exemplar.

### S10 — recovered content and qualification

The Master provides the skill definition, connector set, worked repair and all three tiers. The tiered practice uses explicitly invented texts and scenarios, so those drills do not require reproducing the named prose or song. The definition-level worked repair names Harrison's Kirrali prose and an Archie Roach song about the Stolen Generations. The exact prose title/edition and song/recording/lyric version and rights basis remain unverified. The source's 5-minute drill protocol refers to four disconnected paragraph pairings; the full three-tier sequence expands beyond that brief protocol and should be checked for alignment when constructing the split.

### Cross-cutting source authority and placement status

The email thread records the publisher's explicit correction that the S.2–S.12 tiered sets already exist in the Master, and that the Master chunks are dated copies for supply while the live Google Docs remain canonical. It also records that the separate Drills workbook was not supplied because its tiered sets duplicate the Master's. The source recovery therefore does **not** establish that these email exports are the latest live canonical version or that any particular alternative draft was inserted.

### Revised blocker classification

| Evidence item | S03 | S06 | S10 |
|---|---|---|---|
| Complete skill definition | Located in Master chunk 1 | Located in Master chunk 2 | Located in Master chunk 3 |
| Remedial / reinforcement / forward tasks | Located in Master chunk 1 | Located in Master chunk 2 | Located in Master chunk 3 |
| Learner directions and self-checks | Located | Located | Located |
| Dated email draft / correction history | Separate alternative S03 draft and correction located; not placed | No separate alternative draft established in this pass | No separate alternative draft established in this pass |
| Exact original named source and edition | Kirrali text, pp. 9 and 31; title/edition unresolved | Pearson/Whitlam speech source; exact citation unresolved | Harrison/Kirrali prose and Archie Roach song; exact editions unresolved |
| Rights status | `NOT_ASSESSED` | `NOT_ASSESSED` | `NOT_ASSESSED` |
| Live canonical read-back / workbook placement | Not verified | Not verified | Not verified |

### Revised next steps

1. Compare the three recovered Master sections with the immutable Atom records line by line and capture exact wording, task counts, tier progression, diagnostic triggers, loop wiring and any contradictions.
2. Recover the canonical live Skills Bank document or obtain an explicit publisher read-back confirming that the 25 November re-cut remains controlling.
3. Identify the exact Kirrali work and edition; the Pearson/Whitlam speech source; and the Harrison prose work plus Archie Roach song/recording. Preserve bibliographic provenance without copying protected text into the repository.
4. Review the complete drill text pedagogically and technically before extraction. Do not treat the three-tier content as automatically correct merely because it exists.
5. Only then draft example-free core skill atoms and separately linked exemplar metadata. Any exemplar with unresolved rights or missing source locators remains blocked from classroom assembly.

**Disposition remains unchanged:** S03, S06 and S10 source Atoms remain hash-identical and quarantined; no replacement Atom, exemplar object, manifest change, index rebuild or classroom-release approval has been made. The earlier missing-content blocker is narrowed, not cleared.
