# Atomic Estate Production Studio

GitHub is the Studio control plane and authoritative production record. Each video has one permanent, independently addressable production shell for its entire lifecycle. The factory advances that shell; it does not replace it with temporary batch folders.

## Production structure

- `videos/registry.json` — inventory and links to permanent video shells.
- `videos/_template/` — canonical shell template; never treated as a production video.
- `videos/<video-id>/` — one shell per actual video unit.
- `voice/` — production voice profiles, ingestion batches, synthesis jobs and approved output metadata.
- `progress/` — dated production progress and decisions.

The video shell holds identity and source/Atom references, brief, script, storyboard, recording plan, thumbnail brief, edit plan, captions, asset pointers, QA evidence and release history. Each stage updates the same shell and preserves history.

## GitHub-only operating rule

Manifests, source, scripts, workflow definitions, decisions, QA and audit records live in GitHub. Large/private media and model weights are not placed in the public repository. Their shells contain opaque storage references, checksums and access/rights metadata. GitHub Actions validates and advances metadata; it must not report media rendering or voice synthesis as complete without a real engine result and output checksum.

## Identity

Use stable video IDs and existing `atom_ids` for curriculum linkage. Do not create duplicate Atom or Skill identities. A video ID identifies a production occurrence, not a learning Atom.
