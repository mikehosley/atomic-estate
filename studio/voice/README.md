# Voice factory records

The production voice workbench is separate from learner capture and from the frozen voice-analysis benchmark.

## Directories

- `profiles/` — approved voice profile metadata and authorization references.
- `ingestion/` — one JSON manifest per recording batch.
- `synthesis/` — one immutable JSON request/result record per synthesis job.
- `assets/` — approved asset metadata and lineage pointers.
- `benchmarks/` — separate analysis benchmark metadata only; no learner audio is copied into production.

Raw audio, transcripts containing personal data, model checkpoints and weights stay in restricted storage. GitHub contains only approved metadata, hashes, schemas, logs and opaque storage references.

A manifest exported from the Studio is a local file until it is committed. The UI must not claim it has saved to GitHub until a commit exists.
