# Permanent Video Production Shell

This directory is the durable GitHub control record for one video from intake through release. The production factory operates on this shell; stations do not maintain disconnected records.

## Directory contract

- `video.json` — canonical identity, source pins, state, batch membership and release status.
- `README.md` — operator entry point and station map.
- `script/` — approved narration and transcript versions.
- `storyboard/` — scene plan, visual direction and timing.
- `recording/` — slate, takes register, pickups and performer consent reference.
- `thumbnail/` — thumbnail brief, variants, exports and QA.
- `edit/` — edit decisions, graphics, sound and project references.
- `captions/` — caption source, synchronized captions and validation.
- `assets/manifest.json` — every media asset, provenance, usage scope and checksum.
- `qa/` — instructional, rights, accessibility and media QA evidence.
- `release/` — final export manifest, publication metadata and release record.

Empty stage folders are retained deliberately. Their presence means the station has a defined home, not that work is complete.

## Lifecycle

INTAKE → ASSEMBLY → REVIEW → STUDIO_READY → RECORDING → EDITING → THUMBNAIL → CAPTIONING → MEDIA_QA → RELEASE_READY → RELEASED.

The current state is recorded in `video.json`. State transitions require evidence and must not be inferred from a folder or filename.

## Operating rules

1. Pin the exact lesson packet version and source commit.
2. Treat this shell as the persistent source of truth for this video.
3. Record every station output and asset reference here.
4. Keep binary media in the approved studio object store or Git LFS; commit manifests, hashes, small text assets and control records to GitHub. Never commit learner PII, credentials or unapproved source scans.
5. Do not overwrite a recorded/released version. Add a versioned change or pickup record.
6. A thumbnail job belongs under this video's `thumbnail/` directory and is linked from `video.json`.
7. A video can be in production while the assembly line prepares other videos. Batch membership never blocks the next lesson.
8. Commercial release is distinct from internal recording and requires all rights, consent, instructional and media QA evidence.

## Station ownership

| Station | Persistent home |
|---|---|
| Script and editorial | `script/` |
| Storyboard | `storyboard/` |
| Recording | `recording/` |
| Thumbnail Station | `thumbnail/` |
| Editing | `edit/` |
| Captions | `captions/` |
| Asset provenance | `assets/` |
| Quality assurance | `qa/` |
| Release | `release/` |

## Automation

Repository workflows discover video shells by `video.json`, validate their state and required files, and generate batch queues. The factory must never move a video to a later state merely because an earlier station's folder exists.
