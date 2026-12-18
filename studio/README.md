# Atomic Estate Production Studio

GitHub is the Studio control plane and authoritative production record. Each video has one permanent, independently addressable production shell for its entire lifecycle. The factory advances that shell; it does not replace it with temporary batch folders.

## Production structure

- `videos/registry.json` — inventory and links to permanent video shells.
- `videos/_template/` — canonical shell template; never treated as a production video.
- `videos/<video-id>/` — one shell per actual video unit.
- `voice/` — production voice profiles, ingestion batches, synthesis jobs and approved output metadata.
- `progress/` — dated production progress and decisions.

The video shell holds identity and source/Atom references, brief, script, storyboard, recording plan, thumbnail brief, edit plan, captions, asset pointers, QA evidence and release history. Each stage updates the same shell and preserves history.

## Media lifecycle: process briefly, publish to YouTube, delete the working copy

**YouTube is the destination for finished published video. GitHub is not a video archive.** Do not retain finished video files in GitHub after publication. During production, keep media only in the temporary working area needed by the active production steps.

Five days is the aspirational maximum residence time for unassimilated or unpublished working material. It is a target for the complete production flow, not permission to delete source material before its required processing or validation is complete. Every temporary media item must have an owner, purpose, creation time, expiry/deletion deadline and disposition state.

For a finished video:
1. Render to temporary working storage.
2. Upload the final candidate to the intended YouTube destination.
3. Verify the returned YouTube video ID/URL, processing completion, playback, audio/video integrity, captions and visibility settings.
4. Record publication metadata, checksum, QA evidence and the YouTube reference in the permanent GitHub video shell.
5. Delete the temporary rendered video and intermediate exports once verification and any required short rollback window are complete. Record deletion confirmation.

For voice clips, use the same short-lived working-media principle: retain only what is required for authorized ingestion, processing, model work, synthesis, audition and acceptance. After the required derived assets and evidence are verified, delete temporary clips according to their retention deadline. Do not delete an original recording before its authorized purpose, lineage, backup and disposition requirements have been satisfied.

YouTube hosts the published final output; it is not a destination for raw footage, unassimilated source recordings, private learner audio, model weights or working drafts. Do not treat YouTube availability as a substitute for an independent rights/permission record or a verified publication record.

## GitHub-only control plane

Manifests, source, scripts, workflow definitions, decisions, QA, hashes, retention deadlines, deletion receipts and publication references live in GitHub. Large/private media and model weights are not placed in the public repository. Their shells contain opaque storage references only while processing requires them; remove expired references when the media is deleted.

GitHub Actions validates metadata and enforces expiry checks. It must not report media rendering, upload, deletion or voice synthesis as complete without real execution evidence. The system should alert/escalate overdue items; it must not silently delete material that is on legal hold, awaiting human approval or needed to complete a required processing step.

## Identity

Use stable video IDs and existing `atom_ids` for curriculum linkage. Do not create duplicate Atom or Skill identities. A video ID identifies a production occurrence, not a learning Atom.
