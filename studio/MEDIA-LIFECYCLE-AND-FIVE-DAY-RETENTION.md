# Media Lifecycle and Five-Day Retention Policy

**Status:** Operating policy — aspirational five-day service level  
**Control plane:** GitHub  
**Publication destination:** YouTube for finished video

## 1. Core rule

GitHub is the production control plane and durable metadata/audit ledger. It is not the repository for video files, raw audio, voice clips, rendered outputs or other large media. Finished video is published to the designated YouTube channel. Temporary media exists only to complete the production operation that requires it.

The target is to assimilate, publish or otherwise disposition every temporary, unassimilated or unpublished media item within five calendar days of intake/creation. Five days is an aspirational maximum, not an automatic deletion trigger that overrides safety, rights, processing or approval requirements.

## 2. Lifecycle states

Use explicit states for each media asset or batch:

- `received` — intake registered; not yet validated.
- `processing` — active authorized processing is underway.
- `awaiting_review` — output exists and requires human listening/viewing or QA.
- `assimilated` — required derived asset, metadata and lineage have been accepted.
- `published` — final video has been uploaded and publication verified on YouTube.
- `deletion_due` — processing/publication is complete and temporary media is eligible for deletion.
- `deleted_verified` — deletion was executed and independently recorded.
- `exception_hold` — deadline cannot be met because of a documented legal, rights, safety, approval or technical dependency.

Every item must record: stable asset/batch ID, media class, owner, purpose, created_at, retention_deadline, lifecycle_state, required next action, storage reference while live, SHA-256 where technically available, and final disposition evidence.

## 3. Video publication sequence

1. Create/update the permanent GitHub video shell.
2. Render and stage the candidate in temporary working storage.
3. Upload to the intended YouTube channel.
4. Verify the YouTube video ID and canonical URL, processing completion, playback, audio/video integrity, captions, metadata and intended visibility.
5. Record the publication result, final media checksum, QA result, publication timestamp and YouTube reference in the permanent shell.
6. Mark temporary render/intermediate files `deletion_due`.
7. Delete temporary media after verification and any explicitly configured short rollback window; record deletion confirmation and timestamp in GitHub.

A YouTube upload response alone is not proof of successful publication. A failed or incomplete upload remains unpublished and must be retried or escalated before its deadline.

## 4. Voice and other clip sequence

Register each authorized clip/batch with its checksum, technical metadata, authorization evidence and restricted working-storage reference. Process only for the permitted purposes. Preserve source-to-segment, source-to-transcript, model and synthesis lineage in manifests. After the required derived output, QA and human acceptance are verified, mark temporary inputs/working copies for deletion and record the deletion receipt.

Do not delete an original recording before its authorized purpose, required verification, legal hold or backup obligations are complete. If those requirements prevent five-day disposition, use `exception_hold`, name the accountable owner, state the reason and set a review date. This is a visible exception, not a silent extension.

Learner audio, personal data, voiceprints and private transcripts require separate restricted handling and must not be copied into public GitHub or the general production voice corpus.

## 5. Durable versus temporary records

**Keep in GitHub:** scripts, storyboards, captions, non-sensitive manifests, asset IDs, hashes, source/Atom links, authorization references, QA evidence, retention deadlines, exception records, deletion receipts and YouTube publication references.

**Do not keep in public GitHub:** raw video, rendered video, raw/derived audio, voice clips, learner recordings, private transcripts, model weights, credentials or private storage URLs.

YouTube is for the finished publication, not raw footage, private learner media, model checkpoints or unpublished working drafts. A YouTube reference does not replace rights, consent, QA or publication evidence.

## 6. Automation and controls

GitHub Actions should:
- validate required lifecycle fields and timestamps;
- calculate/report days in custody and flag items approaching or exceeding five days;
- fail or alert on missing owner, purpose, deadline or disposition;
- require a documented exception for overdue material;
- record verified upload/deletion outcomes only when a real connected execution reports them;
- never claim that an upload, render or deletion occurred based only on a manifest or button click.

Deletion must be performed by an authorized storage integration with auditable confirmation. If no deletion connector is configured, the system may create a deletion task and mark it `deletion_due`, but must not claim `deleted_verified`.

## 7. Operating metric

Report, at minimum:
- median and maximum days from intake to assimilation/publication/deletion;
- percentage of items dispositioned within five days;
- count and age of active exceptions;
- count of temporary media items past deadline;
- publication verification failures;
- deletion tasks awaiting confirmation.

The target is a short-lived production pipeline with durable metadata—not a growing archive of media files.
