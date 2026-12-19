# Voice factory records

The production voice workbench is separate from learner capture and from the frozen voice-analysis benchmark.

## Directories

- `profiles/` — approved voice profile metadata and authorization references.
- `ingestion/` — one JSON manifest per recording batch.
- `synthesis/` — one immutable JSON request/result record per synthesis job.
- `assets/` — approved asset metadata and lineage pointers.
- `benchmarks/` — separate analysis benchmark metadata only; no learner audio is copied into production.

## Short-lived media policy

Voice clips follow the same lifecycle as video working files: temporary media is held only while needed for authorized ingestion, transcription, segmentation, training, synthesis, audition and acceptance. Five days is the aspirational maximum for unassimilated or unpublished working material. Every clip/batch must carry a creation timestamp, owner, purpose, retention deadline and disposition state.

Do not delete an original merely to meet the target if its authorized processing, required verification, legal hold or backup obligations are incomplete. Instead flag the exception, assign an owner and record the reason and next review date. Once the required output and evidence are verified, delete temporary media and record a deletion receipt. Keep only the durable non-sensitive record: asset ID, checksum, lineage, authorization reference, QA result, disposition and any required restricted-store reference while it remains live.

Raw audio, transcripts containing personal data, model checkpoints and weights stay in restricted temporary storage—not the public GitHub repository. Learner audio remains separately permissioned and must never be routed into production voice cloning or synthesis by default.

A manifest exported from the Studio is a local file until it is committed. The UI must not claim it has saved to GitHub until a commit exists.
