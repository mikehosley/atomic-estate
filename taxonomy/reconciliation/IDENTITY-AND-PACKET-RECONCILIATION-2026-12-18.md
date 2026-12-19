# Atomic Taxonomy — Identity and Packet Reconciliation Findings

**Date:** 2026-12-18  
**Repository:** mikehosley/atomic-estate  
**Branch:** atomic-taxonomy-cutover  
**Status:** Evidence-backed findings; no production records changed.

## 1. Executive result

The first content-level reconciliation identifies three distinct issues:

1. Atom identity is stable in the registry census, with two unresolved Year 10 supersession conflicts.
2. Container IDs are not a separate identity namespace. The manifest has no repeated IDs within itself, but inspected container IDs include curriculum codes that also appear as Atom IDs.
3. The packet format and source-record lifecycle need separate validation contracts. ASB-PACKET-1 requires a complete packet header, while source-native Atom records may remain PRE_PACKET until packetization.

No existing Atom ID, curriculum code, source locator, or production record was renamed or deleted.

## 2. Atom registry census

Source: index/atom-address-registry-2026-12-17.json.

| Measure | Recorded value |
|---|---:|
| Registry records | 1,022 |
| Unique Atom IDs | 1,022 |
| Source-native Markdown | 368 |
| Canonical Year 10 Markdown | 29 |
| Year 1–9 mirror Markdown | 275 |
| Structured lexical JSON | 627 |
| Verified mirror links | 275 |
| Identity conflicts | 2 |
| Registry errors | 0 |

The physical-record counts sum to 1,299 because mirror records are additional representations of canonical identities; they are not additional Atoms.

### 2.1 Year 10 ELAW conflicts

The registry identifies two exact pairs:

- WA10ELAW1(a): source-native path atoms/year-10/elaw/atom--year-10--elaw--separable--wa10elaw1-a.md; rebuild path canonical/scsa_y1_9/y10/records/elaw/atom--year-10--elaw--separable--wa10elaw1-a.md.
- WA10ELAW1(b): source-native path atoms/year-10/elaw/atom--year-10--elaw--separable--wa10elaw1-b.md; rebuild path canonical/scsa_y1_9/y10/records/elaw/atom--year-10--elaw--separable--wa10elaw1-b.md.

The registry says both records are preserved and the rebuild claims to replace a JOB 1 record, but no governed supersession decision exists for either pair.

**Cutover rule:** preserve both objects and their evidence; record any proposed supersession as pending; do not select a winner or collapse either pair automatically.

### 2.2 WA1ELAI1 cross-type label collision

The source-native Atom at atoms/year-01/elai/atom--year-01--elai--separable--wa1elai1.md declares id WA1ELAI1 and parent WA1ELAI1. The corresponding container at containers/year-01/elai/container--year-01--elai--bank--wa1elai1.md also declares id WA1ELAI1 and source_container_id WA1ELAI1.

The container manifest and body identify WA1ELAI1 as a WA curriculum code. The Atom registry independently identifies WA1ELAI1 as a canonical Atom ID. This is a cross-type identity collision and a container-identity defect, not a duplicate canonical Atom ID.

**Applied on the cutover branch:** preserve WA1ELAI1 as the Atom ID and external curriculum mapping code. The container now has a separate CTN identity, and WA1ELAI1 is retained as its typed legacy alias. The same separation has been applied to all 256 container records. References elsewhere are not globally rewritten: a WA1ELAI1 reference may still mean the Atom or curriculum code, so resolution remains typed and context-dependent.

## 3. Container manifest census

Source: containers/manifest.json.

| Measure | Recorded value |
|---|---:|
| Manifest records | 256 |
| Remedial containers | 248 |
| Year 10 completion drafts | 3 |
| IELTS intake parent drafts | 5 |
| Duplicate IDs inside manifest | 0 |
| Records missing body_sha256 | 0 |
| files_written counter | 252 |

The current manifest population is 256. The files_written counter is 252, four fewer. Its fold-back note says the register was completed for four additional records (WA5ELAP2, WA6ELAP2, WA10ELYC3, WA10ELYC4) on 2026-12-16. Treat 252 as a historical write counter, not the current manifest population. Preserve the discrepancy as audit evidence.

Two Year 10 draft entries, WA10ELYC3 and WA10ELYC4, have null source_doc_id. Their manifest entries identify local files of record as the source basis. These require local-source provenance and file-hash reconciliation, not invented Google Doc IDs.

The WA5ELAP2 and WA6ELAP2 gap notes say the local file was placed in a semester volume but no Google Docs source document exists for the container. The semester volume is a placement destination, not proof of original Google Docs provenance. Preserve this distinction.

The five IELTS entries are explicitly draft intake parent records. They must remain draft/intake objects and must not be promoted silently to approved instructional containers.



## 3.1 Permanent container identity allocation and relabel

The registry taxonomy/registries/container-identity-registry-v1.json allocates 256 permanent IDs in the CTN namespace, CTN-000001 through CTN-000256. Allocation order was lexicographic by legacy path for this initial population; the registry is authoritative and IDs must never be regenerated or renumbered after additions.

The one-shot relabel has been applied to the isolated atomic-taxonomy-cutover branch:
- All 256 container frontmatter id fields now hold the CTN identity.
- The prior value is preserved in legacy_id.
- source_container_id is preserved unchanged as source-native provenance.
- All 256 original file paths remain unchanged in this pass.
- All container bodies remain unchanged.
- containers/manifest.json now indexes the CTN id and retains legacy_id plus source_container_id.
- taxonomy/migrations/container-id-migration-2026-12-18.json records the one-to-one migration ledger.

This is a branch-level migration, not a production/default-branch cutover. The pre-cutover snapshot remains intact.

## 3.2 Hash-scope audit result

The first full-population audit compared the manifest's legacy body hash against every local Markdown body and reported 252 mismatches. That comparison was invalid for the 252 records whose hashes were measured from external Google Docs rather than the repository Markdown files. The audit was corrected to distinguish hash scopes.

The corrected audit passed:
- 256 of 256 container files present and inspected.
- 0 duplicate legacy IDs in the original manifest.
- 226 legacy labels overlap with Atom IDs; each now has a distinct CTN identity.
- 4 local-file-of-record body hashes compared; 4 matched, 0 mismatched.
- 252 external Google-Doc body hashes retained as source-document hashes and not incorrectly compared to local Markdown.
- 256 whole-file SHA-256 digests computed.
- 4 records are local-file-of-record cases: WA5ELAP2 and WA6ELAP2 have Google Doc IDs that identify placement volumes only; WA10ELYC3 and WA10ELYC4 have no Google Doc IDs.
- 252 records retain external Google Doc body-hash references.
- 0 audit errors.

The one-shot migration script also recomputes and records whole-file SHA-256 after relabel, including file byte length, in the identity registry and manifest. External source-document body hashes are preserved with their original scope; they are not represented as whole-file hashes.

## 4. ASB-PACKET-1 schema reconciliation

Evidence inspected:

- canonical/schemas/atomic_skills_bank_entry.schema.json defines packet_header but does not include it in the top-level required array.
- docs/ASB-PACKET-FORMAT-SPEC-2026-12-16.md says every serialized ASB-PACKET-1 packet carries a complete packet_header. It also says source-native canonical Atom storage may remain in its source-native representation until packetization, and a record without a complete header remains explicitly PRE_PACKET.

The optional packet_header can be consistent with the lifecycle only if the existing schema validates the source-native Atom record, not the packet envelope. The specification separately requires a complete header at packetization.

**Cutover rule:** do not simply add packet_header to the existing schema's required list. Define two explicit contracts:
- A source-record contract for canonical Atom records, with lifecycle/standing indicating PRE_PACKET or packet-ready state.
- An ASB-PACKET-1 envelope contract that requires the complete header and validates packet-specific fields.

Before finalizing those contracts, inspect the live corpus and validation scripts to establish which records are source-native, which are packetized, and whether any validator treats all canonical records as packets.

The packet specification's example includes fields not currently declared in the schema's packet_header definition, including substrate_ref_field, substance_definition, verified_by, doctrine, advancement_atom_id, remedial_atom_id, reinforcement_atom_id, and priority_basis. The envelope contract must be reconciled field-by-field against the standing specification.



### 4.1 Validator implementation resolves the current scope more precisely

The inspected validator, scripts/validation/validate_canonical_atom_population.py, scans only canonical/atoms/cambridge_k6/*.json. It validates those structured lexical-entry records against atomic_skills_bank_entry.schema.json and independently requires the ASB-PACKET-1 header plus its full verification, rests_on, sequence, priority, and review fields. It also recomputes the canonical substance hash while excluding packet_header and checks prerequisite/routing references and sequence collisions.

The separate scripts/validation/audit_atom_packet_corpus.py scans source-native Markdown under atoms/. It counts packetized Markdown records separately from source Atoms not packetized; it does not impose the lexical JSON packet validator on every Markdown Atom.

Therefore the observed design is more specific than a generic two-schema split:
- The structured lexical JSON corpus under canonical/atoms/cambridge_k6 is packetized stock and is subject to the packet-header and substance-hash gate.
- Source-native Markdown Atoms under atoms/ can remain PRE_PACKET and are audited under their own frontmatter, catalogue, identity, and mirror rules.
- The JSON Schema's top-level required list remains incomplete relative to the Python packet validator: the validator requires packet_header by code even though the schema does not. The schema should be corrected to express the actual lexical packet contract, while the Markdown source-record contract remains separate.
- The packet specification and schema still need a field-by-field reconciliation because the specification's example contains additional packet fields not declared in the current schema.

This is an implementation-level schema/validator drift, not evidence that all 1,022 registry entries should carry ASB-PACKET-1 headers.

## 5. Migration ledger rules established

1. Preserve every current Atom ID exactly; never mint a replacement Atom ID to solve a path or label defect.
2. Keep framework/curriculum codes in mapping records, not object-identity namespaces.
3. Give every container a permanent ID in a namespace distinct from Atom IDs and framework codes.
4. Maintain a typed legacy-ID alias map; aliases are not identities and must not be resolved by string equality alone.
5. Keep source-native Atom records, packet envelopes, containers, substrates, and assemblies as distinct object types.
6. Preserve Year 10 rebuild conflicts as unresolved lineage/supersession cases until explicit evidence supports a governed decision.
7. Preserve draft state for the three Year 10 completion containers and five IELTS intake parents.
8. Distinguish source origin from placement destination; a Google Doc containing a placed item is not necessarily its original source.
9. Preserve historical counters and gap notes as audit evidence while generating corrected current indexes from authoritative records.
10. A SHA-256 on a container body is not automatically a SHA-256 of the complete file, nor a Git blob SHA. Record the hash scope explicitly.

## 6. Remaining blockers

- Inspect Atom validation scripts and packet audit workflows to determine actual schema use and PRE_PACKET/packetized population.
- Inspect all container records and references to legacy container IDs, curriculum codes, and Atom IDs.
- Establish deterministic, collision-free container-ID allocation and typed alias mapping for all 256 records.
- Reconcile the four-record files_written counter difference and local-source evidence for WA10ELYC3/4.
- Build a content-level migration ledger across all three repositories and workshop external Drive assets.
- Compute whole-file SHA-256 digests independently of Git object IDs and record each digest's byte scope.
- Keep Year 10 ELAW supersession decisions pending until governed evidence is available.

## 7. Cutover status

**Not ready for production cutover.** This report is additive evidence on the working branch. No production structure or content was moved, renamed, or deleted. The next implementation step is to inspect validators and all container references, then construct the typed identity registry and migration ledger. The one-shot cutover remains gated on complete accounting and deterministic validation.
