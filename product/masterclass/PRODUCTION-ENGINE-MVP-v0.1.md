# Masterclass Production Engine — MVP v0.1

**State:** implemented as a conservative metadata-to-packet builder.  
**Scope:** senior lesson occurrence registry (Grades 10–12) first. The Cambridge Primary / SCSA K–9 corpus is inventoried separately and is not silently treated as video-script-ready.

## Run

From the repository root:

```bash
python scripts/build_video_packets.py
python -m unittest tests.test_video_packet_builder -v
```

The default output directory is `build/video-packets/`. It contains one JSON packet per grade/lesson and an `index.json` summary. Generated output is local build output; do not commit generated packets until reviewed.

## What the MVP does

- Reads the dated senior occurrence registry and groups records by grade + lesson.
- Resolves each occurrence to its repository source file.
- Extracts explicit statement text and source metadata only.
- Checks for lesson preamble/body files referenced by the occurrence record.
- Counts unresolved anchors and missing statement text.
- Produces a packet with explicit source gaps and release gates.
- Leaves script, storyboard, and rights evidence empty unless later populated through a separately reviewed workflow.

## What it deliberately does not do

- It does not invent narration, examples, exercises, answer keys, or assessment rubrics.
- It does not infer rights from a citation, source listing, or repository publication.
- It does not convert a curriculum code into a verified teaching outcome.
- It does not declare any video publishable while rights evidence is unresolved.
- It does not represent the full K–12 estate as complete.

## Gate semantics

| Gate | PASS condition |
|---|---|
| Occurrence sources | Every occurrence file in the lesson is present |
| Lesson preamble | Every referenced preamble file exists |
| Lesson body | Every referenced body file exists |
| Anchor resolution | All occurrences have resolved anchors |
| Statement capture | Every loaded occurrence has explicit statement text |
| Rights clearance | Must be separately documented; never auto-passed |

The engine currently sets rights clearance to `UNRESOLVED` by design. Therefore it cannot issue `VIDEO_PACKET_READY` until a rights-evidence workflow is implemented and reviewed.

## Current source truth

The senior registry dated 2026-12-17 declares 4,771 occurrences: G10 375, G11 2,373, G12 2,023. It reports 340 code-resolved anchors and 4,431 explicitly not-yet-supported anchors. Those are occurrence/anchor facts, not mastery or production-readiness measures.

The repository README reports Cambridge Primary English 0058 coverage and SCSA K–12 spine status. Those are curriculum-bank claims, not proof that each grade has a complete lesson script, printable book, or cleared video asset. The Cambridge Lower Secondary framework and senior mapping gaps remain explicit.

## MVP acceptance criteria

1. Reproducibly create one packet per distinct grade/lesson in the registry.
2. Preserve source occurrence identity and file paths.
3. Expose missing source files rather than silently dropping them.
4. Never fabricate script content.
5. Never auto-clear rights.
6. Unit tests prove the blocking behavior.

## Next increment

Add an approved lesson-source adapter for the held preamble/body records, a rights register with evidence references, then generate the first fully sourced script/storyboard packet from one complete lesson. Only after human instructional and rights review should a lesson enter video production.

## Repository read-back audit (2026-12-18)

A fresh recursive tree and registry read-back established:

- Registry records: 4,771.
- Distinct grade/lesson packet groups: 558 (G10: 183; G11: 200; G12: 175).
- Occurrence source files present: 4,771 of 4,771.
- Senior occurrence Markdown files in the tree: 4,777.
- Files under the referenced `pipeline/` source directory: 0.

The last point is a hard source gap: the occurrence records name preamble and body JSON paths, but those targets are not present in the current repository tree. The builder therefore should report the affected packets as blocked. The 558 lesson groups are packet shells, not 558 finished lessons or videos.
