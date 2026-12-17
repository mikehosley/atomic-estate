# Skills Bank–First Masterclass MVP v0.1

**Build rule:** the existing Skills Bank is the source of truth. The Masterclass is a pedagogical and delivery assembly over existing Atom IDs, not a parallel content bank.

## Source silos

- `index/atom-address-registry-2026-12-17.json` — canonical identity and source address.
- `atoms/` and `canonical/atoms/` — existing source-native and structured Atom content.
- `containers/manifest.json` and `containers/` — diagnostic, practice, progression and application material.
- `canonical/families/13_canonical_families.json` — family definitions.
- Existing packet headers and couplers — sequence and prerequisite logic.

## MVP build

Run:

```bash
python scripts/build_skills_bank_mvp.py
python -m unittest tests.test_skills_bank_mvp -v
```

The build writes local JSON artifacts to `build/skills-bank-mvp/`:
- `master-index.json`
- `silos.json`
- `containers.json`
- `identity-conflicts.json`
- `source-gaps.json`

Each silo is grouped by the existing level and family fields. Each Atom retains its existing Atom ID and source path. Markdown statements and structured lexical definitions are extracted from their source records; they are not rewritten by the builder. Container content is carried from its source file with section headings indexed.

## Safety and quality rules

1. Existing Atom IDs are the only canonical skill identities.
2. Curriculum codes, lesson labels, family names and delivery asset IDs do not become Atom IDs.
3. Source gaps remain visible; missing content is never synthesized.
4. The two known Year 10 identity conflicts remain explicit and unresolved until governed.
5. Rights are not inferred from repository presence or citation; release stays blocked until rights evidence is recorded.
6. Atom validation, curriculum crosswalk validation, pedagogical quality review and video QA remain distinct gates.
7. A silo is not automatically a course, lesson, printable book or video script.

## Scope boundary

The initial engine builds a structured source inventory and silo package from the bank. The next increment adds deterministic pedagogical assembly: select a target Atom set, resolve prerequisite order, attach the corresponding container probe/practice, and generate a teacher/student/video packet proposal with every claim linked to source Atom IDs. It must not add unsupported objectives, examples, or assessment criteria.

## Current source facts

The Atom address registry dated 2026-12-17 declares 1,022 canonical Atom IDs across 368 source-native Markdown records, 27 canonical Year 10 records, 275 verified mirrors and 627 structured Cambridge lexical records. It declares two unresolved Year 10 identity conflicts. The container manifest reports 248 remedial containers, three separate Year 10 draft containers and five IELTS draft intake parents. These are source-bank inventory facts, not claims that every grade is commercially or pedagogically release-ready.
