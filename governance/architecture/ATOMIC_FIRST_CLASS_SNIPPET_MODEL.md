# First-Class Snippet Object Model

**Status:** Proposed architecture for reconciliation; not yet approved or deployed
**Version:** 0.1.0

## 1. Decision

A snippet is a first-class, independently identifiable, typed, addressable object. It is not necessarily an Atom, a file fragment, or a passive piece of content. A snippet may represent content, information, an event, a request, an instruction, a question, an answer, evidence, a decision, a transaction, a media segment, or another declared object kind.

A snippet may be stored, referenced, routed, transformed, evaluated, assembled, acted upon, or used to originate a response series. It may also be the result of a response series. These capabilities do not make every snippet executable: actions are performed only by authorized processors under policy.

## 2. Relationship to other estate objects

| Object | Responsibility | Boundary |
|---|---|---|
| Atom | Governed unit of knowledge, meaning, instruction, or other canonical atomic information | A snippet does not become an Atom merely because it is small or reusable. |
| Snippet | Independently addressable typed unit of content, information, activity, event, evidence, or other declared object | A snippet may stand alone or relate to one or more Atoms, Assets, messages, packets, or assemblies. |
| Asset | Concrete digital object or rendition, such as an audio/video file or document | A snippet may reference a span or segment within an Asset; the Asset retains byte-level identity and integrity. |
| Message | Communication object containing one or more snippets | A message is not the identity of each snippet it contains. |
| Signal | Typed event or request that communicates intention, state, or a coordination instruction | A signal may address a snippet; a snippet may itself be the subject or payload of a signal. |
| Packet | Transport envelope carrying payload references and control information | A packet transports snippets; it does not own their identity. |
| Response series | Governed workflow initiated by an origination and coordinated through signals | A snippet may originate, participate in, or result from a response series. |
| Assembly | Composition of typed objects into a larger work or experience | Assembly preserves member identities and explicit ordering/relationship data. |

## 3. Snippet capabilities

A snippet may have one or more declared roles:

- **Representational:** text, speech segment, image region, video segment, transcript span, structured data fragment.
- **Semantic:** question, answer, definition, explanation, claim, objective, example, misconception, translation.
- **Instructional:** prompt, hint, instruction, feedback, assessment item, remediation step, reinforcement activity.
- **Operational:** request, command proposal, event, notification, decision, status, transaction, workflow input.
- **Evidentiary:** learner response, assessment evidence, QA finding, approval record, provenance assertion.
- **Compositional:** lesson segment, scene, slide, caption, voice-over segment, reusable assembly component.

Roles are typed and extensible. Do not infer a snippet's role from its filename or storage location.

## 4. Identity, granularity, and lineage

Every persistent snippet receives a stable snippet ID independent of filename, repository, message ID, packet ID, storage provider, or parent object. A snippet may have versions and explicit lineage relationships such as derived_from, transcribed_from, segmented_from, translated_from, corrected_from, supersedes, or responds_to.

A snippet can be nested or segmented, but parent-child relations do not erase the identity of either object. If a snippet is extracted from an audio/video Asset, record the source Asset ID and a precise locator (time range, frame range, byte range, page/region, or text offsets as appropriate). If the snippet is revised, preserve the prior version and record derivation.

Do not force all snippets into a single universal content schema. Use a stable common identity/envelope with typed payload contracts selected by snippet_type and schema_version.

## 5. Addressing and signaling

Every signal may address a snippet directly using a typed reference. Every message containing multiple snippets must preserve snippet boundaries and ordering. Each snippet may inherit message-level context, but may override intention, destination, or processing requirements when explicitly declared.

Snippet-level signaling supports:

1. independent routing and processing;
2. separate intentions within one message;
3. selective extraction and transformation;
4. distinct rights, privacy, safety, and retention rules;
5. independent acknowledgement, validation, quarantine, retry, and completion;
6. response-series origination and chaining;
7. precise audit and evidence references.

Context inheritance must be explicit and deterministic. A receiver must be able to distinguish inherited context from snippet-level overrides. Missing required context is a validation failure, not permission to guess.

## 6. Examples

### 6.1 Inbound learner voice

One audio submission may be segmented into utterance snippets. Each snippet is associated with the authenticated learner session and active activity context. One may be an answer, another a request for help, and another a correction. Each can be routed to a different authorized evaluation or feedback path. Voice characteristics alone must not authenticate a child.

### 6.2 Scheduled media production

A lesson video Asset may contain scene snippets, voice-over snippets, caption snippets, and review-evidence snippets. Each has its own identity, timing/locator, intended use, production state, and QA result. A failed voice-over snippet can be regenerated without rebuilding unrelated approved scenes, subject to assembly validation.

### 6.3 Knowledge and instructional material

A definition snippet, worked-example snippet, misconception snippet, and question snippet may each be independently retrieved and assembled around an Atom or learning objective. The Atom remains the governed knowledge/instruction identity; snippets are addressable components and expressions.

## 7. Required controls

- Stable typed IDs and versioned snippet contracts.
- Explicit source, parent, lineage, and locator references where applicable.
- Hashes for exact digital payloads; hashes do not replace semantic identity.
- Rights, privacy, child-safety, access, and retention classifications at the appropriate granularity.
- Schema validation and typed relationship validation.
- Idempotent signal handling and auditable state transitions.
- No execution authority embedded in a snippet; authorization is checked by the receiving service.
- Preserve original source evidence when creating derivatives.
- Never silently merge, overwrite, or discard distinct snippets because their text or media appears similar.

## 8. Migration rule

Do not bulk-convert existing fragments into snippets based only on file size, headings, paragraphs, or filenames. First census candidate populations, identify their semantic and operational roles, establish stable IDs and lineage, and run dual-read validation. Existing Atom IDs, Asset IDs, message IDs, and packet IDs remain in their respective namespaces.

## 9. Non-claims

This is a target object model. It does not claim that snippet registries, segmenters, snippet-level routing, or runtime execution are implemented. Those require schemas, validators, registries, event handling, and controlled pilots.

## 10. Attribution at snippet granularity

Every persistent snippet carries an attribution assessment state: attributed, unattributed, unknown, or disputed. This is mandatory even when no author is currently known. Attribution assertions may identify multiple contributors and roles, with evidence references and explicit confidence. Attribution may be inherited from a parent/source object only through a declared inheritance rule; the record must identify the source of that inheritance.

The existing historical author-attribution code system is preserved as a separate legacy reference. Its exact code value and namespace are stored without parsing or normalization until the original codebook and semantics are recovered. The legacy code is never reused as a snippet, Atom, Asset, Packet, or person identifier. See `governance/architecture/LEGACY_AUTHOR_ATTRIBUTION_INTEGRATION.md`.

Attribution is not ownership, licensing, permission, or publication clearance. Those remain separate rights and governance records. Unknown authorship must remain unknown rather than being guessed.
