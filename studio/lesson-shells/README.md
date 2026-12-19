# K–12 Trilingual Lesson Shell System

Canonical control plane for one permanent GitHub shell per lesson in Mathematics, English and Arabic, Kindergarten through Year 12.

## Contract
- A lesson shell is keyed by immutable `lesson_id`; its canonical identity uses `atom_ids` (no parallel skill identity).
- `video.json` is the current operational pointer. `versions/vNNNN/` stores immutable version snapshots.
- Every version pins source commit, source paths, source SHA-256 values, packet version, and dependency versions.
- Any content/source change creates a new version and change record. Never rewrite a version already used by a batch, recording, or release.
- Subject and grade coverage are reported from verified source records. Missing source material is an explicit gap, never a fabricated lesson.
- Git stores control records, scripts, metadata and hashes. Approved media binaries live in approved object storage or Git LFS; never commit credentials or learner PII.

## Layout
```
studio/videos/<video_id>/
  README.md
  video.json
  versions/v0001/version.json
  script/
  storyboard/
  recording/
  thumbnail/
  edit/
  captions/
  assets/manifest.json
  qa/
  release/
  tools/                 # per-shell wrappers/config where needed
```

## Commands
```bash
python scripts/lesson_shells.py inventory --repo .
python scripts/lesson_shells.py scaffold --catalog studio/lesson-shells/lesson-catalog.json --repo .
python scripts/lesson_shells.py validate --repo .
python scripts/lesson_shells.py snapshot --shell studio/videos/<video_id> --repo .
python scripts/lesson_shells.py report --repo .
```

Scaffold is idempotent: existing shells are never overwritten. Snapshot creates a new immutable version and advances the pointer only after validation. CI runs validation and coverage reporting on every change.
