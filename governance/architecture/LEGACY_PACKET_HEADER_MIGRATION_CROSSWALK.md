# Legacy Atom Packet-Header Migration Crosswalk
Version: 0.1.0
Date: 2026-12-18
Status: PROPOSED — no source records rewritten

## Purpose

The existing Atom JSON contract contains an optional `packet_header` object labelled `ASB-PACKET-1`. It combines source verification, learning dependencies, curriculum sequencing, instructional priority and review timing. The new estate-wide packet model separates transport/transfer control from Atom semantics.

This crosswalk prevents a destructive field move. It defines the destination of each legacy field before any bulk migration.

## Field-by-field disposition

| Legacy field | Meaning in current Atom record | New owner | Migration rule |
|---|---|---|---|
| `packet_header.format` | Legacy packet wrapper version | Migration evidence | Preserve in migration ledger; do not copy as Atom identity |
| `verification.substrate_ref` | Source/substrate locator | Atom provenance / source registry | Retain typed source reference on the Atom provenance record; packet may independently reference the payload asset |
| `verification.substance_sha256` | Hash of the Atom's substance/content | Atom content-integrity evidence | Preserve as Atom content hash with explicit hash scope; do not confuse with packet manifest hash or asset-byte hash |
| `verification.verified_on` | Date content/source verification was performed | Atom verification event | Convert to append-only verification event; retain original date |
| `rests_on.prerequisite_atom_ids` | Learning prerequisites | Atom dependency graph | Keep on Atom as typed `prerequisite_atom_ids`; never treat as packet routing dependencies |
| `rests_on.necessity` | Whether prerequisites are necessary | Atom dependency semantics | Keep with Atom dependency declaration |
| `sequence.stage` | Curriculum or learning stage | Atom curriculum placement / taxonomy mapping | Preserve as typed curriculum placement; do not use as transfer sequence |
| `sequence.family` | Knowledge/skill sequence family | Atom taxonomy placement | Preserve as Atom metadata |
| `sequence.ordinal` | Atom order within a knowledge sequence | Atom taxonomy placement | Preserve as Atom sequence ordinal |
| `priority_class` = `EXAM_LOAD_BEARING` / `STANDARD` / `SUPPLEMENTAL` | Instructional/exam significance | Atom pedagogical classification | Keep as Atom priority/standing; never map to packet transport QoS |
| `review_by` | Scheduled review date for Atom content | Atom governance lifecycle | Keep as Atom review date; packet expiry is a separate field |

## New packet-only controls

The packet envelope owns transfer-specific controls that do not currently exist in the Atom record or must be independently declared:

- `packet_id`, `packet_type`, `purpose`, `owner`;
- sender/receiver and destination/workflow routing;
- transfer group, chunk index/count and reassembly rules;
- transport priority/QoS and delivery deadline;
- packet manifest digest and payload inventory;
- receipt acknowledgement and validation outcome;
- packet state, retry/quarantine/rejection and expiry;
- audit event references.

Packet-level dependencies describe what must be present to process or assemble the packet. They are not a substitute for Atom learning prerequisites.

## Hash-scope separation

At least four distinct hashes may exist and must never be compared as if they describe the same bytes:

1. **Atom substance hash** — the canonicalized or explicitly scoped Atom content.
2. **Asset hash** — exact bytes of one concrete audio/video/image/document/data rendition.
3. **Packet manifest hash** — exact canonical manifest bytes describing the packet envelope and payload inventory.
4. **Archive hash** — exact bytes of a tarball/zip or other archive; each archive member also has its own exact-byte hash.

Every hash record must declare its algorithm and scope. A filename, exported Markdown rendering, packet JSON, archive, and source-native object are not interchangeable hash targets.

## Required migration evidence

For every legacy Atom record carrying `packet_header`, record:
- Atom ID and source repository/ref/path;
- original record hash and original `packet_header` bytes;
- field-by-field extracted destination;
- unchanged Atom content hash and its scope;
- new packet ID only if a real transfer packet is created;
- validator version and before/after results;
- exceptions, unresolved fields and reviewer approval.

No packet should be fabricated merely to satisfy a schema. The packet is created when an actual transfer, staged handoff, batch or assembly input exists. The Atom remains independently addressable without a packet.

## Cutover order

1. Census all `ASB-PACKET-1` records and packet-header variants across repositories.
2. Classify each field using this crosswalk; report unknown fields rather than dropping them.
3. Introduce Atom dependency/provenance fields and packet/asset manifests side by side.
4. Run dual-read validation and compare semantic equivalence.
5. Update producers to emit Atom records and packet envelopes separately.
6. Update consumers to resolve typed Atom, Asset, Packet, Source and Assembly references.
7. Remove the legacy embedded field from the active Atom schema only after all records and consumers pass parity checks.
8. Retain original records, hashes, migration ledgers and rollback snapshots.

## Fail-closed rules

- Missing Atom prerequisites are not repaired by inventing packet dependencies.
- Packet delivery priority cannot override Atom progression integrity or release gates.
- Packet acceptance cannot imply Atom verification or content approval.
- A valid asset hash does not prove source rights, consent or pedagogical correctness.
- Unknown legacy fields are quarantined for review; they are not silently discarded.
