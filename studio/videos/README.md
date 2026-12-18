# Permanent video shells

One GitHub shell per actual video. The shell is created once from a verified inventory row and remains the canonical production record throughout planning, scripting, recording, editing, QA and release.

## Required contents

```
studio/videos/<video-id>/
  video.json
  brief/brief.md
  script/script.md
  storyboard/storyboard.json
  recording/recording-plan.json
  thumbnail/thumbnail-brief.md
  edit/edit-plan.json
  captions/captions.vtt
  assets/asset-manifest.json
  qa/qa-record.json
  release/release-record.json
  history/CHANGELOG.md
```

All files begin as explicit draft/not-started records. Missing media is represented by an empty asset list or opaque pending reference, never by a fabricated file. Every media asset records its checksum once produced. Each state transition is committed to the same video shell.

## Registry and inventory integrity

`registry.json` is the index of actual shells. A shell may only be generated from a verified inventory row with a stable video ID and source reference. The current production correspondence cites 1,278 countable video units, but the complete enumerated inventory must be reconciled before bulk shell creation. Never manufacture 1,278 IDs from a count.

The template is not counted as a video. A registry row is counted only when its permanent shell exists.
