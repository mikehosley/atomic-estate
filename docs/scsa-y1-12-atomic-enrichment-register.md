# Build Register — Cambridge K-6 Build State & SCSA Years 1–12 Atomic Enrichment

Opened 15 Dec 2026 under the owner's order of 15 Dec 2026 (13:43–13:46):
execute the Drive build programme immediately; the priority is the atomic
information stock of the Skills Bank — the Cambridge K-6 build and the SCSA
lessons Years 1–12 at the atomic level. All writes in this run were MCP
direct writes to `master`. The repository is PRIVATE (sandbox) for the
duration of the build; visibility is not changed in either direction
except on the owner's word.

Counts convention: REAL = on origin/master and read back; PLANNED =
registered here, not yet built; GAP = named absence with its reason.

---

## Part 1 — Cambridge K-6 build state after this run (REAL)

Canonical K-6 atom records on master: **180** across all 13 families,
every tranche gated by `scripts/hooks/validate_atomic_skills_bank.py`
(valid: true, 0 errors, per tranche package) before writing.

| Family | Records | Tranche commit |
|---|---|---|
| ELAP (44-atom spine) | 44 | 5b38e05328c4cc454b67331bf3e13f2a3f0692a1 |
| ELAI | 10 | 316ffd0039564549f44207e58795eece355485e8 |
| ELALA | 12 | d58dc346aff0efc164caaf3fc88d41dc41375bed |
| ELAT | 10 | 1111d10d1504345d1b1072319d8c75691b88bba5 |
| ELAW | 10 | 042ceb08adf509292af98c5762ba60b38dd4f8a4 |
| ELICO | 10 | b8834164ad0759f472700980261c2239918ba06e |
| ELICR | 9 | 3600efcb8cbad27b9dac56ff11a950e16510e17a |
| ELIEN | 12 | 7ee578de32dc5734ae64d954d305c8bef5a23510 |
| ELIEX | 10 | c1b58e41b54635a38f7867f9b3621f2f06cb42f6 |
| ELYA | 19 (18 new + 'lead' sample) | 09f9802d58b36b9a423cfc8f01b4fc0d40731d36 |
| ELYC | 12 | ca9ddb39d95cc27f39b2e33aa8c630834aa4ccff |
| ELYI | 13 (12 new + 'fat chance' sample) | 5d0070333abf0e8626c3099c08e094d7d90b90c8 |
| ELYT | 9 | 066d308b7e89c0eee4d559f12971ff036e1e669e |

Placement and gate commits:

- Package placement (step 1): 9b15464b2953c65ebfe8d384e0828df2ef019777 —
  master build package at root, canonical schema / spine / families,
  spec documents in `docs/`, validator in `scripts/hooks/`.
- CI and guards (step 2): 7b37446fa8ad607a5ab69b6e0d02b8691a2722f3 —
  `.pre-commit-config.yaml`, KB/PII guard, SCSA freeze guard, pipeline
  prospecting gate and tri-level router modules. All six local gate tests
  passed (validator clean; freeze guard fires on a staged frozen path;
  PII guard fires on planted student data; gate clears 1913, drops 2001;
  router tiers correct).

Notes on the K-6 records:

- `ATOM-ELICO-000001`: the v2.0.0 master package holds this slot as a
  sentinel (NULL_SOURCE_DATA). The canonical ELICO record at the same ID
  is now populated ('retell', Stage 2, 2Ri.01) — the ingestion fill the
  sentinel was preserved for. The delivered package at the repository
  root is unchanged, as received.
- Objective codes beyond the package samples' own (1Rw.01, 4Rv.02,
  6Ri.05, 2Ri.01) are desk-assigned sequence references in the same
  pattern, pending verification against the Cambridge Primary framework
  document, which is not in the estate. GAP (verification), not error.
- **Resolution (15 Dec 2026 — A3 verification + estate-wide sweep):**
  the verification above was run (register item A3;
  `docs/a3-cambridge-objective-verification-2026-12-15.md`) and the
  flag closes as ERROR, in full: 0 of 180 codes verified — 86 did not
  exist in the framework, 94 existed but did not cover the atom. All
  180 records now cite real covering 0058 objectives; 20 are flagged
  no-direct-objective (the A5 watch set). The package samples' own four
  codes failed as well; the delivered package stands unmutated, as
  received, superseded by the canonical records. Root cause and the
  estate-wide sibling sweep: `docs/code-verification-sweep-2026-12-15.md`.
  Standing rule (controller configuration,
  `frameworks.code_verification_rule`): no curriculum code enters a
  record without verification against the source document itself.
- ELAP records carry container type STANDARD_POS_NOUN, following the
  v2.0.0 package's own spine record; the schema enum has no phoneme type.

## Part 2 — SCSA Years 1–12 stock as it stands (REAL)

The SCSA estate already in this repository (13 Dec 2026 layout, untouched
by this run):

- **Containers: 254 files** (`containers/`) — 246 remedial containers for
  Years 1–9 from the 18 semester volumes, WA10ELAW1 as +1 DRAFT, 5 IELTS
  intake parent records (DRAFT), and 5 senior-examination containers.
  By band: Y1 31, Y2 30, Y3 29, Y4 29, Y5 26, Y6 25, Y7 26, Y8 25, Y9 25,
  Y10 1, senior-examination 5.
- **Atom catalogue files: 326** (`atoms/`), by band: year-01 37, year-02
  36, year-03 32, year-04 31, year-05 30, year-06 27, year-07 26,
  year-08 27, year-09 27, year-10 2, year-12 1, grade-10 15,
  grade-10-and-senior 1, grades-11-12 3, years-11-12 1,
  senior-examination 30.
- **Catalogue documents: 4** (`catalogue/`), including the rebuild atom
  catalogue of 13 Dec 2026 and the IELTS distillation register.
- **Pipeline syllabi** (`pipeline/stage1-syllabi/`): Australian Years
  1–12 syllabi (12) and Cambridge syllabi (15) held as REAL records.
- Container family census (existing bank, from `containers/manifest.json`):
  ELYC 36, ELYA 27, ELAP 25, ELAT 22, ELAI 18, ELIEX 18, ELIEN 13,
  ELALA 48, ELICO 9, ELICR 9, ELYI 9, ELYT 9, ELAW 3 — 246 remedial.

Named GAPs already on the record (`containers/manifest.json`):

- **WA5ELAP2** and **WA6ELAP2** — reading-fluency containers whose texts
  exist only as local desk files; never placed in a semester-volume Doc;
  not migrated, never invented. Anchors WA5ELAP1 / WA6ELAP1.

## Part 3 — What SCSA atomic enrichment still requires (GAP analysis)

1. **Schema crosswalk not built.** The SCSA stock stands in the 13 Dec
   layout (catalogue `.md` records and container texts). It does not yet
   exist as v2.0-schema JSON records with front/back couplers and status
   diagnostics, the form the K-6 build now uses. No SCSA atom has been
   converted in this run (per the run order: register first).
2. **Canonical SCSA directory is a marker only.** `canonical/scsa_g10_12/`
   holds the tree-spec `.gitkeep` freeze marker. The Grades 10–12 stock
   has not been copied into the canonical tree; the freeze guard now
   rejects any staged change under that path, so a future placement is a
   deliberate desk operation, not an accident.
3. **Years 11–12 are thin.** Atom files: years-11-12 1, year-12 1,
   grades-11-12 3 — against grade-10 15 and senior-examination 30. The
   senior book's atom-level coverage for 11–12 leans on the shared
   senior bands; a per-year split is GAP.
4. **WA5ELAP2 / WA6ELAP2** (above) cannot be enriched until their source
   placement is decided; the texts are not in any Doc or in this repo.

## Part 4 — Tranche order for the SCSA enrichment workstream (PLANNED)

- **T-S1 — Crosswalk specification.** Define the field mapping from the
  326 catalogue records and 254 containers to the v2.0 record schema
  (which catalogue fields become couplers; standing — separable / fused —
  becomes which diagnostics). Desk work; no stock moves.
  - **STATUS — BUILT 15 Dec 2026 (register A11).** The specification was
    applied as the crosswalk itself: `docs/a11-ts1-australian-crosswalk-2026-12-15.md`
    + `canonical/crosswalk/a11-ts1-crosswalk-2026-12-15.json`. Spine rows 273:
    CARRIED (Cambridge-verified) 86 · CARRIED IN PART 70 · NOT CARRIED 117
    (14 no-fit in span; 103 out of span — Years 7–10 await a verified Lower
    Secondary base). Atoms 326 and containers 256 files carry per-item carry
    states, so per-learner crossover simulation is computable from the data.
    WA-side sentence fidelity remains T-S5; all rows are flagged unverified
    on the WA side. A Gemini-lane packet for the same crosswalk stands HELD
    at gate G8; this build satisfies its §3 specification so the two
    reconcile if the lane return lands.
- **T-S2 — Years 1–9 remedial conversion.** Family by family, ELAP first
  (25 containers), converting container texts to canonical records under
  `canonical/atoms/scsa_y1_9/<FAMILY>/`, each tranche validator-gated.
  Originals in `containers/` stay untouched as the source register.
- **T-S3 — Years 10–12 placement.** Copy-only placement of the G10–12
  stock into `canonical/scsa_g10_12/` under a desk-ruled freeze-guard
  override for the placement commits; monoliths stay frozen throughout.
- **T-S4 — WA5ELAP2 / WA6ELAP2 source decision.** Owner/desk decision on
  placing the two local container texts into semester-volume Docs; only
  then migration.
  - **STATUS — RUN 16 Dec 2026 (evening).** The reconciliation is recorded
    at `docs/ts4-wa5elap2-wa6elap2-reconciliation-2026-12-16.md`.
    Determination: the codes are carried by the reading-fluency bodies
    (SCSA's revised v8.0 sentences for both codes are fluency sentences in
    both SCSA versions — phonics currency check, 12 Dec 2026; the gather's
    spelling sentences match neither); the spelling/morphology bodies
    stand as spelling rungs under WA5ELAP1 / WA6ELAP1, their
    `former_number` carried as history, with no claim on the ELAP2 codes.
    The fluency container texts stand in the Year 5 / Year 6 Semester 1
    volumes, verified by read-back the same evening; migration (the
    16 Dec placement conversion) stands completed. The spine skeleton's
    sentences for the two codes are not rewritten — the skeleton is
    uniformly the gather's text, and the divergence stands named on the
    reconciliation record. Both codes' five closing items were closed in
    the same sitting (checker verification notes in the y5/y6 chunks;
    catalogue adoption addendum in
    `catalogue/rebuild-atom-catalogue-2026-12-13.md`).
- **T-S5 — Verification.** Retrieval test re-run against the enlarged
  estate; AssetOS manifest regenerated from the repo census (the
  `sync-assetos-manifest` automation is itself a GAP — see Part 5).

## Part 5 — Conflicts and gaps found during this run

1. **Branch name.** The tree specification names the default branch
  `main`; this repository's default branch is `master`. Work proceeded
  on `master` (owner's instruction). The prepared CI workflow's triggers
  were adapted to `master` and the adaptation is marked in the file.
2. **Lane workflow.** Tree specification Sec 4 directs the run onto
  `lane/gemini`. The owner's instruction for this run: master only, MCP
  direct write, lane branches untouched. The owner's instruction was
  followed; no lane branch was written.
3. **Workflow files cannot be written with the current token.** The
  desk's GitHub token holds no `workflow` scope. Git push was refused
  (remote rejected the `.github/workflows/claude.yml` commit), and the
  Contents API returns 404 for workflow paths. Two files wait on the
  owner granting workflow scope (e.g. `gh auth refresh -s workflow`):
  `.github/workflows/claude.yml` (already prepared 13 Dec; local commit
  bc49153, unpushed) and `.github/workflows/validate-skills-bank.yml`
  (prepared this run; held at `scripts/ci/validate-skills-bank.yml`).
  Everything else in the CI wiring — pre-commit config, both guard
  hooks, the validator — is live in the repo and locally proven.
4. **Hook 3 depth.** The tree specification's Hook 3 describes per-file
  schema validation of every file under `canonical/atoms/cambridge_k6/`.
  The validator script as delivered validates package files. The build
  therefore gates on per-family tranche packages (each containing the
  spine, the families, and that family's records). A per-file linter
  implementing the spec text literally is PLANNED, not built.
5. **AssetOS sync workflow.** `.github/workflows/sync-assetos-manifest.yml`
  is named in the tree with no body specification. Not built. GAP.
6. **Local clone state.** Local `master` still stands at bc49153 (the
  unpushed workflow commit); origin/master advanced past it through MCP
  writes in this run. The clone's working tree mirrors origin content
  for everything this run produced. The desk should rebase or reset the
  local clone onto origin/master before the next git-route work.

## Counts summary

- REAL: 180 canonical K-6 atom records (13 of 13 families), 13 tranche
  packages, 3 gate hooks + pre-commit config + 2 pipeline modules,
  package placement + 4 spec/register documents in `docs/`.
- PLANNED: SCSA tranches T-S1 to T-S5; per-file schema linter;
  AssetOS sync workflow.
- GAP: workflow-scope grant (2 workflow files held); WA5ELAP2 /
  WA6ELAP2 source placement; Years 11–12 per-year atom split.
- CORRECTION (15 Dec 2026, sobering-view audit §5 item 16): "Cambridge
  Primary framework document for objective-code verification" is struck
  from the GAP list — A3 closed it the same day: the 0058 v2.1 framework
  was harvested as the comparison base (581 objectives) and all 180
  canonical codes were verified against it
  (docs/a3-cambridge-objective-verification-2026-12-15.md). The register
  line as originally written stands in this register's history; this note
  is the correction of record. The documents govern over the register.
