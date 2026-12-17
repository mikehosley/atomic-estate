# Engagement silo — repository findings register

**Inspection baseline:** `v2-accretive-content-aggregation` and its ancestors, inspected 17 December 2026.  
**Implementation branch:** `v2-engagement-knowledge-base`  
**Disposition:** Corrective actions are isolated to this branch.

| ID | Finding | Evidence inspected | Risk | Corrective action | State |
|---|---|---|---|---|---|
| ENG-F-001 | No dedicated Engagement method register was present in the inspected V2 tree. | Recursive tree and relevant file searches. | Methods remain dispersed and cannot be lifecycle-managed consistently. | Add typed method schema, permanent IDs, lifecycle and registry. | Implemented (initial) |
| ENG-F-002 | Existing reusable instructional methods must not be duplicated. | Existing supplemental jigsaw filing, active-listening and feedback-literacy records. | Duplicate content and divergent versions. | Jigsaw is now represented by a typed method record that points to the original asset and records the Git blob algorithm/identity; no duplicate source filing created. | Implemented (jigsaw mapping; other assets queued) |
| ENG-F-003 | No Engagement experiment/result register was identified. | V2 schema and registry inventory. | Recommendations could be mistaken for validated practice. | Add experiment schema, pre-registration fields, result records and append-only audit events. | Implemented (schema; pilots pending) |
| ENG-F-004 | No onboarding-specific record was identified. | Recursive V2 tree search. | Audience readiness and entry barriers are not connected to engagement methods. | Add onboarding schema and seed record with effectiveness measures. | Implemented (initial) |
| ENG-F-005 | No dedicated video/YouTube engagement method system was identified. | Recursive V2 tree search. | Audience retention metrics and production choices are not systematically converted into testable methods. | Added MTH-ENG-0004, official YouTube analytics source provenance, and separate attention/retention/completion measures. Production workflow and controlled video pilots remain outstanding. | Implemented (initial method) |
| ENG-F-006 | Existing substrate pipeline supports rights-gated, hash-preserving acquisition but is not an Engagement method pipeline. | `v2/tools/process_substrates.py`, substrate/anchor schemas and Purgatory tests. | A research article or AI suggestion could be treated as a validated method. | Reuse substrate/anchor provenance; add Engagement-specific evidence assessment and lifecycle gates. | Partially implemented |
| ENG-F-007 | The inspected public repository branches did not expose the canonical `AE2-GOV-001` document or its eight-discipline definition. | Recursive tree on main, governance-mapping and aggregation branches; repository code search. | Cannot honestly certify exact discipline-by-discipline conformance without the governing text. | Keep this branch isolated; map every Engagement control to the canonical eight disciplines when the authoritative record is located. Do not invent the missing definitions. | OPEN — governance mapping gate |
| ENG-F-008 | Existing instructional validation statuses do not establish experimental effectiveness. | Existing instructional atom schema and V2 entity plan. | A structural or instructional validation could be confused with a measured engagement result. | Keep method lifecycle, evidence quality and experiment outcomes separate. | Implemented (initial) |
| ENG-F-009 | Video analytics contain ambiguous signals. | Official YouTube retention guidance: intro retention, top moments, spikes and dips. | Spikes can reflect confusion/rewatching; views and watch time can be misread as learning. | Record analytics as attention/engagement evidence only; require independent learning measures for learning claims. | Implemented (method rule) |
| ENG-F-010 | Learner-identifiable records cannot be stored in the public repository. | Existing seven-entity mapping and evidence/privacy boundary. | Exposure of student identity or raw work. | Reject known identifying/raw-content fields; use aggregate metrics and opaque references. | Implemented (initial structural gate) |
| ENG-F-011 | Initial methods lacked pre-registered, executable pilot plans. | Initial experiment schema existed but no experiment records were present. | Method proposals could remain untested and pilots could begin without a declared baseline or measurement plan. | Added EXP-ENG-0001 (YouTube opening matched comparison) and EXP-ENG-0002 (classroom jigsaw feasibility pilot), indexed them, and extended registry validation to check experiment identity and method linkage. | Implemented (plans only; experiments not run) |

## Explicit non-findings

- This audit does not establish that no Engagement-related content exists anywhere in Drive, collaborator branches or private working systems. It establishes only what was found in the inspected repository refs and paths.
- No local experiment has yet validated any seed method.
- A passing structural test does not validate a method's effectiveness.
- The current privacy scanner is a first-pass key-name denylist, not a full data-loss-prevention system.

## Immediate dependencies

1. Locate and read the authoritative `AE2-GOV-001` eight-discipline text, then publish a traceable control mapping.
2. Inspect all candidate existing instructional and media assets before creating further method records.
3. Add stronger immutable event storage and external chain-head/checkpoint integration consistent with the estate's audit architecture.
