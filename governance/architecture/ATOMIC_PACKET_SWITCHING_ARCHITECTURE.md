# Atomic Packet-Switching Architecture
Version: 0.1.0
Date: 2026-12-18
Status: PROPOSED CONTROL STANDARD — reconciliation branch only

## 1. Decision

Atomic Taxonomy is an atomic-driven enterprise. Every governed object has one stable identity and a typed role. Packets provide the estate-wide control plane for transferring, validating, routing, staging, assembling, and releasing content and media assets.

The packet model applies across text, structured data, audio, video, images, documents, source captures, software artifacts, and archives (including tarballs). It is not limited to lessons or to voice production.

This is an architectural proposal recorded on the reconciliation branch. It does not change production `main` or declare unresolved repository-authority questions settled.

## 2. Object model and boundaries

| Object | Owns | Does not own |
|---|---|---|
| Atom | Smallest independently governed unit of meaning, knowledge, instruction, or other declared atomic information | File path, transport, binary storage, packaging |
| Asset | A concrete digital object or rendition: audio clip, video, image, PDF, source file, archive, etc. | Curriculum identity or packet routing |
| Packet | Transfer/control envelope for one or more typed payload references; routing, sequence, priority, expiry, verification, rights and lifecycle | Atom identity; permanent source identity; storage implementation |
| Container (CTN) | Stable identity for a durable source grouping, collection, or bounded corpus | Packet transfer semantics or Atom identity |
| Assembly | A validated ordered or dependency-aware composition of atoms, assets and packets into a lesson, course, publication or production batch | New duplicate identities for its members |
| Substrate | Immutable source evidence or source-native material with provenance and integrity evidence | Approval to teach, publish or redistribute |

Identity is independent of repository, directory, filename, storage provider and transport. A move or repackage does not create a new Atom or source identity. A materially new rendition creates a new asset version/identity linked to its parent asset.

## 3. Packet-switching control model

Packets are independently addressable and independently verifiable. A receiver must be able to validate, quarantine, retry, route or reject one packet without invalidating unrelated packets in the same batch.

The model borrows control principles from packet-switched networks:

- **Addressing:** stable packet ID and typed destination/consumer references.
- **Segmentation:** large payloads may be divided into independently hashed chunks or member assets.
- **Sequencing:** sequence number and assembly/group identity permit deterministic reconstruction.
- **Routing:** destination, purpose, workflow stage and consumer contract are explicit.
- **Priority / QoS:** declared service class, deadline and processing constraints.
- **Integrity:** cryptographic digest for the complete payload and, where applicable, every chunk/archive member.
- **Acknowledgement:** receipt, validation, acceptance, rejection and retry are distinct events.
- **TTL / expiry:** review-by, expiry and retention are explicit; expiry never silently deletes evidence.
- **Fault isolation:** one corrupt, missing, rights-blocked or unsafe payload is quarantined independently.
- **Reassembly:** only an assembly contract may determine order and completeness; filenames alone never define sequence.

This is an estate governance and production-control model, not a claim that the current platform implements a network protocol or guarantees network-level delivery.

## 4. Packet lifecycle

1. **Declare** — create packet ID, type, purpose, owner, source references, destination and expected payload inventory.
2. **Stage** — place payloads in approved storage; keep secrets and restricted raw media out of public repositories.
3. **Seal** — compute payload byte length and SHA-256; compute chunk/member hashes where relevant; freeze the manifest.
4. **Transmit / hand off** — transfer the packet and its manifest; record sender, receiver, timestamp and transfer reference.
5. **Receive** — acknowledge receipt separately from content validation.
6. **Verify** — check hashes, schema, completeness, media metadata, rights, safety and policy gates.
7. **Quarantine or accept** — failed packets remain preserved but cannot enter downstream assemblies.
8. **Assemble** — resolve dependencies and sequence using explicit typed references.
9. **Release** — record approval, release version, consumer and publication destination.
10. **Retain / expire** — apply retention policy; expiry triggers review or access restriction, not silent evidence destruction.

State transitions must be append-only audit events. A packet must not be marked accepted merely because it was uploaded or received.

## 5. Voice and media controls

Each raw recording, cleaned derivative, generated voice clip, mastered clip and encoded delivery rendition is a distinct asset record with lineage to its parent. Do not overwrite the raw master.

A voice packet should include, where applicable:
- script Atom IDs and frozen script revision/hash;
- lesson or assembly ID;
- asset ID and rendition role (raw_master, edit, generated, mastered, delivery);
- codec/container, sample rate, bit depth, channels, duration and byte length;
- asset SHA-256 and optional chunk hashes;
- speaker-consent reference and permitted use scope (without storing sensitive identity documents);
- rights holder, provider/model, generation request reference and settings reference;
- pronunciation/content QA, human approval and release state;
- storage locator and access classification.

Raw private voice masters and credentials remain in access-controlled storage. GitHub stores manifests, contracts, non-sensitive provenance and hashes, not private raw voice recordings or secrets. A voice clip can serve an Atom without becoming an Atom.

## 6. Tarballs, bundles and bulk transfer

A tarball is an archive asset carried by a packet, not a container identity and not an opaque substitute for a manifest.

For every archive:
- hash the exact archive bytes;
- record archive format, compression, byte length and creation tool/version;
- enumerate members with normalized relative paths, byte lengths and SHA-256 hashes;
- reject absolute paths, traversal segments, symlinks/hardlinks unless explicitly permitted, device nodes and unexpected executable content;
- detect duplicate normalized paths and case-fold collisions;
- enforce member-count, expanded-size and compression-ratio limits;
- verify the extracted member inventory against the sealed manifest;
- preserve the original archive and extraction report as evidence.

Large archives may be segmented into chunks. Each chunk has index, expected count, byte range/length and digest. Reassembly must reproduce the exact archive SHA-256 before extraction.

## 7. Identity and reference rules

- Atom IDs identify atoms only.
- CTN IDs identify containers only.
- Asset IDs identify concrete digital objects/renditions only.
- Packet IDs identify packet envelopes only.
- Assembly IDs identify compositions only.
- Source IDs identify source works/editions or source captures only.

Cross-type string collisions are prohibited in new data. Legacy collisions are resolved with typed references and preserved aliases; never perform untyped global replacement.

A packet may reference many Atom IDs and assets. An asset may be referenced by many packets. A packet does not own or mint the identity of the objects it carries.

## 8. Canonical records and storage

GitHub is the control plane for schemas, manifests, policy, code, audit summaries and release records. Binary payloads live in storage appropriate to their sensitivity, size, durability and access needs. The manifest records an immutable locator or resolvable storage reference; a hash proves byte identity, not availability or rights.

No single storage provider is assumed. Provider migration changes the locator and transfer event, not the underlying asset identity.

## 9. Required controls and gates

Minimum fail-closed checks:
1. unique typed identity;
2. schema validity;
3. required provenance and source linkage;
4. exact payload hash and byte-length match;
5. complete packet/member inventory;
6. safe archive path and expansion checks;
7. rights and consent scope;
8. privacy/access classification;
9. Atom/assembly dependency resolution;
10. media technical conformance;
11. content and learner-safety review where applicable;
12. explicit human or policy-authorized release.

Integrity, rights, privacy and learner-safety failures block release. Missing evidence is not interpreted as approval.

## 10. Refactoring sequence

1. Freeze and inventory existing packet headers, schemas, voice manifests, AssetOS records, tarball workflows and production scripts.
2. Adopt one packet envelope and one asset manifest contract; map legacy fields without deleting them.
3. Build validators and audit-event transitions before changing producers.
4. Migrate voice pilot and generated clips as the first reference implementation.
5. Migrate tarballs and bulk imports using archive-member inventories and safe extraction.
6. Adapt lesson, video, document, source-acquisition and publication pipelines to emit/consume packets.
7. Reconcile overlapping repository manifests and retire duplicate active authorities only after parity tests.
8. Run shadow validation, compare results, then switch producers and consumers in a controlled cutover.
9. Keep rollback snapshots and migration ledgers; do not delete source payloads or historical evidence.

## 11. Non-goals

- Turning every asset into an Atom.
- Treating every file as a packet.
- Requiring binary payloads to be stored in Git.
- Treating a hash as proof of copyright permission, provenance truth or storage availability.
- Allowing packet priority to bypass validation, rights, privacy or safety gates.
- Automatically promoting quarantined or expired packets.


## 12. First-class snippets and response-series signaling

A snippet is a first-class, independently identifiable, typed, addressable object. It may be content, information, an event, request, instruction, question, answer, evidence, decision, transaction, media segment, or another declared object kind. It is not automatically an Atom, Asset, Message, Packet, or executable command. See `governance/architecture/ATOMIC_FIRST_CLASS_SNIPPET_MODEL.md` and `governance/schemas/snippet.schema.json`.

Messages may contain multiple snippets. Each snippet retains its own identity, type, version, lineage, and applicable rights/privacy/safety controls. Signals may address a message or an individual snippet. Snippet-level intention and destination may override inherited message context only when explicitly declared; context inheritance must be deterministic and auditable.

Every response-series instance requires an execution signaling layer. Origination signaling declares the initiating intention and context; execution signaling coordinates acceptance, scheduling, readiness, routing, execution, progress, results, branching, retry, escalation, quarantine, cancellation, and completion. The orchestrator resolves intention to a versioned approved response-series definition. Signals express events or requests and never grant authority by themselves.

A snippet may originate a response series, participate in one, or be produced by one. The response series may operate on a snippet independently of other snippets in the same message or Asset, provided the relevant source boundaries, lineage, and assembly requirements are preserved.
