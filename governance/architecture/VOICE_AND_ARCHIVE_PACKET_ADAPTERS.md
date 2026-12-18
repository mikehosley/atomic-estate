# Voice and Archive Packet Adapters
Version: 0.1.0
Date: 2026-12-18
Status: PROPOSED IMPLEMENTATION CONTRACT

## 1. Stage 8 voice baseline observed

The workshop Stage 8 manifest at `pipeline/stage8-voice/manifest--stage-08--voice-render.json` declares 226 openers planned and `render_executed=false`. The associated rendering decision says no provider is selected for production, no master recording/sample approval is evidenced, and batch authorization is not granted.

This adapter design does not change that production gate. It gives the existing pipeline a target packet/asset structure when the pilot is authorized.

## 2. Voice record conversion

The existing flat clip fields map as follows:

| Existing field | New record |
|---|---|
| `lesson_id` | Asset provenance `assembly_id` or typed lesson reference; also packet `atom_ids` where lesson content is atomized |
| `grade` | Lesson/assembly metadata; not asset identity |
| `script_path` | Source locator in provenance |
| `script_sha256` | Script source/content hash with declared hash scope |
| `provider`, `model` | Asset technical metadata / generation provenance |
| `voice_reference_id` | Provider reference identifier; never the raw private voice asset |
| `generation_request_id` | Generation event/audit reference |
| `audio_drive_path` | Asset `storage.storage_ref` |
| `audio_sha256` | Asset exact-byte `sha256` |
| `audio_format` | Asset `media_type` and technical metadata |
| `duration_seconds` | Asset `duration_seconds` |
| `generated_at_utc` | Asset `created_at` and generation audit event |
| `cost_usd` | Generation audit/cost event; not permanent asset identity |
| `qa_status` | Asset status plus explicit QA event |
| `human_approval` | Approval event and release authorization |
| `regeneration_reason` | Derivative lineage / regeneration event |

Each audio rendition receives one Asset ID. Raw master, processed reference, generated pilot, approved master and delivery encodings are distinct assets with explicit parent/derivative links. A batch of lesson clips is a Packet with an explicit group sequence and payload list. The Packet ID does not replace any Asset ID, lesson ID or Atom ID.

The packet's payload list carries asset ID, role, media type, byte length, exact SHA-256, storage reference and any chunk references. Script/lesson references remain typed links, not filenames parsed by convention.

## 3. Voice packet gate

A voice packet cannot be accepted or released unless:
- every payload has a resolvable Asset ID, exact byte length and matching SHA-256;
- the frozen script revision/hash is linked;
- provider/model and generation request provenance are recorded;
- consent and commercial-use scope are approved for the intended use;
- privacy classification and storage access are valid;
- audio decodes and technical metadata is complete;
- pronunciation/content QA passes;
- required human approval is recorded;
- no unresolved regeneration or supersession ambiguity remains.

The raw private master stays outside GitHub in access-controlled storage. GitHub stores the non-sensitive manifest, hashes, QA evidence, provider metadata and release decisions.

## 4. Archive / tarball adapter

No `.tar`, `.tar.gz`, `.tgz`, `.zip`, `.7z` or `.gz` archive payload was found in the 9,588-entry tracked workshop Git tree snapshot inspected for this reconciliation. This is only a repository-tree observation; it does not establish that no archives exist in Drive, other repositories, local systems or external stores.

When archives are located, each archive is represented by one Asset ID and carried by an ARCHIVE or BULK_TRANSFER packet. Required archive metadata:
- exact archive SHA-256 and byte length;
- archive format, compression and packaging tool/version;
- deterministic inventory of every member path, byte length and SHA-256;
- total member count and expanded byte total;
- normalized path and collision audit;
- symlink/hardlink/device-node policy result;
- extraction limits and compression-ratio checks;
- extraction report and exact archive reassembly verification.

A tarball must not be treated as a single undifferentiated blob once its contents are intended for ingestion. The archive remains preserved as the original transport artifact; its members become separately identified Assets only when individually ingested or referenced. Extracting an archive does not automatically create Atoms.

## 5. Tarball safety requirements

Reject or quarantine archives containing:
- absolute paths or parent-directory traversal;
- duplicate normalized paths or case-fold collisions;
- links escaping the extraction root;
- device nodes, sockets or unsupported special files;
- unexpected executable payloads;
- member counts, expanded size or compression ratios above policy limits;
- missing or mismatched member hashes.

Extraction occurs into a clean isolated staging directory. Never extract directly into a live taxonomy, production, or user-data directory. Validate the entire inventory before promotion.

## 6. Implementation order

1. Add packet/asset manifest emitters without changing existing producers.
2. Convert one voice pilot into an Asset record plus a VOICE Packet in shadow mode.
3. Compare old and new manifest fields and verify exact audio hash read-back.
4. Validate the packet lifecycle and release gates with one approved pilot only.
5. Locate external tarballs and inventory them without extracting into production.
6. Build archive validation and member-manifest tooling; test against benign fixtures and malicious-path fixtures.
7. Convert batch production and archive ingestion to the new contracts only after parity and safety tests pass.

## 7. Explicit non-claims

The current Stage 8 plan is not evidence that audio has been rendered. The current workshop repository tree scan is not a complete inventory of external tarballs. Neither voice nor archive assets are approved for release merely because a packet manifest is valid.
