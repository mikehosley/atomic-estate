# Estate-wide reconciliation

**Register:** [estate-reconciliation-register.json](estate-reconciliation-register.json)  
**Version:** 0.1.0  
**Baseline date:** 2026-12-18  
**Status:** baseline_open  
**Working branch:** `reconciliation/estate-wide-baseline-2026-12-18`

## Authority and purpose

The JSON register is the canonical reconciliation record. This Markdown page and the CSV are human-readable views. They do not create a second authority.

This is an evidence-labelled baseline, not a declaration that the estate has been fully audited. Every record distinguishes what was directly verified from what is merely reported or still unresolved. Repository tree counts describe tracked paths at the cited commits; they are not counts of unique intellectual objects.

## Governing rule

Preserve verified intellectual work, stable identities, source provenance, hashes, prerequisite logic, audit evidence, and working code. Do not preserve legacy directory structures, duplicate manifests, or competing authorities merely because they exist.

No content, repository, or historical evidence is to be deleted as part of this register. A retirement disposition applies only after the replacement is verified and migration evidence is retained.

## Initial repository census

| Repository | Branch / ref | Tree entries | Initial finding |
|---|---|---:|---|
| `mikehosley/atomic-estate` | `atomic-taxonomy-cutover` | 7,684 | Taxonomy cutover work; production `main` remains untouched |
| `mikehosley/atomic-estate-workshop` | `master` | 9,588 | Large development and pipeline estate; authority statement conflicts with public repository positioning |
| `mikehosley/what-in-the-world-happened-to-mathematics` | `master` | 234 | Separate historical manuscript and K–12 mathematics product workstreams |
| `mikehosley/chumreap-os` | `main` | 29 | Operational repository located; contract audit pending |
| `mikehosley/tool-shed` | `master` | 214 | Shared tool collection includes teaching, atom-ledger, code-pipeline and voice utilities |

Tree counts are snapshots of the exact commits recorded in the JSON register. They will change as repositories change.

## First findings requiring attention

1. **Competing authority statements.** The workshop README calls the workshop the system of record; the public Atomic Estate repository presents itself as the published standard. These roles must be distinguished explicitly.
2. **Overlapping object trees.** The workshop and Atomic Estate both carry atom and container structures. Content-level reconciliation is required before any duplicate is retired.
3. **External Knowledge Bank.** The workshop manifest reports 3,884 files and 3,447,752,113 bytes, but the underlying external corpus was not inspected in this pass. A manifest is evidence of a claim, not proof that every source object is accessible and hash-matching.
4. **Mathematics separation is sound in principle.** Its README explicitly distinguishes the historical manuscript from the original K–12 mathematics product and labels important curriculum structures as provisional.
5. **Operational systems are only partly located.** Chumreap OS and Tool Shed repositories were found. Halodia, the AssetOS application/current ledger, and Apps Script deployments were not located in the connected GitHub inventory. This is an unresolved search result, not proof of non-existence.

## Disposition meanings

- `KEEP`: retain the component or invariant.
- `RECONCILE`: compare competing implementations, authority statements, or records before selecting a canonical form.
- `COMPLETE`: finish a useful but incomplete implementation.
- `QUARANTINE`: prevent unverified material from entering production while preserving it and its evidence.
- `RETIRE`: remove an obsolete active role only after migration and verification; never silently destroy source evidence.
- `INVESTIGATE`: locate or inspect the component before deciding.

## Audit sequence

1. Repository authority and object identity.
2. Source and rights provenance.
3. Atom, container, and packet population reconciliation.
4. Cross-repository duplicates and divergent copies.
5. Curriculum and prerequisite integrity.
6. Production pipeline and rendered assets.
7. Operational tooling and credentials.
8. Publishing, governance, reporting, and succession.

## Immediate next pass

Enumerate the exact taxonomy branch artifacts and contracts; inspect the workshop's pipeline and manifests; compare atom/container populations by stable IDs and content hashes; and resolve the repository-authority conflict before any destructive restructuring.
