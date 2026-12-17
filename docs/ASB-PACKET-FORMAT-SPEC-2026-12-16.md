# ASB Packet Format Specification

**Format:** ASB-PACKET-1 · **Delivery format:** ASB-DELIVERY-1
**Issued:** 16 December 2026 · **Status:** standing specification

This document specifies the *format* of the Atomic Skills Bank's units of
record: how a unit is addressed, what its header carries, how units declare
what they rest on and in what order they reassemble, how delivery to a
learner is acknowledged, and what form any research return must take to be
accepted into the bank. It contains format only — no records, no source
material, and no learner data. Anyone may build tooling, records, or
compatible banks to this specification.

The design follows packet switching. Knowledge is decomposed into small,
standardised units; each unit carries a header (addressing, verification,
ordering, class) and a payload (its substance); units travel independently
and are reassembled at the point of use; every unit carries what lets a
receiver verify it arrived true.

---

## 1. The unit and its address

The unit of record is the **atom**: the smallest sensible teachable sense.

- Canonical address (atom ID): the stable ID assigned by the authoritative
  Atom catalogue. Existing IDs (including `DH01`, `S01`, and the established
  remedial-bank IDs) remain canonical and are not renamed, prefixed, or
  duplicated. `ATOM-<FAMILY>-<NNNNNN>` is a valid lexical-entry namespace
  where that namespace is already assigned; it is not a universal rewrite
  rule for the estate. A packet carries the Atom's existing ID unchanged.
  Filenames, lesson occurrences, delivery events, and assessment events are
  not Atom identities.
- **Family codes** (the address's routing prefix):

  | Code | Family |
  |---|---|
  | ELAI | English Language Acquisition — Interaction |
  | ELALA | English Language Acquisition — Language Structure & Grammar |
  | ELAP | English Language Acquisition — Phonics & Phonological Spine |
  | ELAT | English Language Acquisition — Text & Discourse |
  | ELAW | English Language Acquisition — Writing Mechanics & Composition |
  | ELICO | English Literacy — Comprehension & Literal Extraction |
  | ELICR | English Literacy — Critical & Inferential Reading |
  | ELIEN | English Literacy — Encoding & Spelling Patterns |
  | ELIEX | English Literacy — Expressive Output & Fluency |
  | ELYA | English Lexical & Vertical Silos — Homonyms/Homophones/Homographs |
  | ELYC | English Lexical & Vertical Silos — Collocations & Word Families |
  | ELYI | English Lexical & Vertical Silos — Idioms & Non-Compositional Phrases |
  | ELYT | English Lexical & Vertical Silos — Tropes, Figurative, Irony & Pragmatics |

- **Container types** (the payload's declared kind), one of:
  `STANDARD_POS_NOUN`, `STANDARD_POS_VERB`, `STANDARD_POS_ADJECTIVE`,
  `STANDARD_POS_ADVERB`, `VERTICAL_HOMOPHONE_HOMONYM`,
  `VERTICAL_SYNONYM_ANTONYM`, `VERTICAL_IDIOM_NON_COMPOSITIONAL`,
  `VERTICAL_FIGURATIVE_IRONY_SARCASM`.

## 2. The header (ASB-PACKET-1)

Every record serialized as an **ASB-PACKET-1 packet** carries a
`packet_header` object. The packet header is the transport/verification
metadata for an existing Atom; it does not create a second identity. The
canonical Atom store may retain its source-native representation (including
Markdown frontmatter) until packetization. At packet creation, the envelope
must carry the exact canonical Atom ID and the complete header below. A
record without a complete header is not a valid ASB-PACKET-1 packet and must
remain explicitly `PRE_PACKET`; it must not be silently represented as
production packet stock.

```json
"packet_header": {
  "format": "ASB-PACKET-1",
  "verification": {
    "substrate_ref": "<the public-domain authority the record's substance is verified against>",
    "substrate_ref_field": "core_lexical_properties.public_domain_source_citation",
    "substance_sha256": "<64 hex chars>",
    "substance_definition": "sha256 over the record serialised as canonical JSON (sorted keys, compact separators, UTF-8), excluding the packet_header key itself",
    "verified_on": "<date>",
    "verified_by": "<the verifying pass or instrument>"
  },
  "rests_on": {
    "prerequisite_atom_ids": ["<atom IDs>"],
    "necessity": "NECESSARY | NONE_DECLARED",
    "doctrine": "<the rests-on doctrine, §3>"
  },
  "sequence": {
    "stage": "<stage or null>",
    "family": "<family code>",
    "ordinal": "<integer>",
    "advancement_atom_id": "<atom ID or null>",
    "remedial_atom_id": "<atom ID or null>",
    "reinforcement_atom_id": "<atom ID or null>"
  },
  "priority_class": "EXAM_LOAD_BEARING | STANDARD | SUPPLEMENTAL",
  "priority_basis": "<the evidence the class was assigned from>",
  "review_by": "<date>"
}
```

Field rules:

- **verification.substrate_ref** — every claim in the record must resolve
  downward to a named authority in the verification substrate (public-domain
  bedrock volumes, held whole). A claim that cannot resolve is flagged, not
  placed.
- **verification.substance_sha256** — the receiver-side checksum. Any
  receiver can recompute it from the record alone and detect drift; a
  standing integrity sweep re-verifies every record mechanically.
- **rests_on.prerequisite_atom_ids** — the record's declared prerequisites,
  mirrored from its front coupler. These are *necessary* edges (§3).
- **sequence** — stage, family and ordinal give the unit's place; the
  routing pointers name the advancement, remedial and reinforcement units,
  so a teaching sequence can be reassembled from headers alone, in any
  order of arrival.
- **priority_class** — the traffic class of the unit:
  `EXAM_LOAD_BEARING` (the unit carries verified coverage of a framework
  objective), `SUPPLEMENTAL` (the unit carries an objective supplementally,
  in its bibliography, under the cross-reference ruling), `STANDARD`
  (framework stock in neither class). The basis is stated on the record.
- **review_by** — the unit's time-to-live. A record past its review-by date
  is expired stock: it does not circulate further until reviewed. A standing
  propagation check hunts expired records and unpropagated changes.

## 3. Rests-on: the ordering doctrine

Three relations organise the bank, and each kind of thing is defined by its
relation:

- **Containers contain.** Grouping by shelf; containment asserts nothing
  about substance or bonding. A container carries a lid — permissions and
  handling only.
- **Compounds bond.** Elements in a specified arrangement whose bonds are
  necessary: remove one element and the unit's identity dies. Compounds are
  load-bearing and testable as units.
- **Composites rest on.** Aggregations whose identity is curatorial: swap or
  remove a component and the whole survives, diminished or revised. A
  composite declares what it rests on; each rests-on edge is flagged
  **necessary** (no substitution — the form itself changes without it) or
  **substitutable**.

The load path runs downward — composite → compounds → elements → substrate
— and every claim must resolve downward or it does not stand. The building
form of the same doctrine: pebbles (individual verified truths) are gathered
as aggregate; aggregate bound by verification is concrete; concrete cast
into form is a **block**, the load-bearing teachable unit lessons rest on.

Couplers declare the permitted traffic between units. A record's front
coupler names its prerequisites, its trigger patterns, and the syntactic
types that may precede it; its back coupler names the syntactic types that
may succeed it, its semantic transformation rules, and its downstream
routing pointers. Syntactic type tags are drawn from the standing tag set
(e.g. `SENTENCE`, `NOUN_PHRASE`, `PARTNER_TURN`, `TEACHER_PROMPT`,
`CLASSROOM_TASK`, `BECAUSE_CLAUSE`, `SPOKEN_RESPONSE`, `TEXT`,
`WRITTEN_OUTPUT`, `WORD`, `WORD_LIST`, `DICTIONARY_LOOKUP`,
`PUNCTUATION`), extended only by a named addition to this specification.

## 4. Delivery and acknowledgement (ASB-DELIVERY-1)

Delivery of blocks to learners is tracked on a separate axis from
attainment, in a per-learner delivery ledger. Attainment says what a
learner has shown; delivery says whether a block arrived and was
acknowledged. Nothing is silently dropped.

States: `DELIVERED`, `ACKNOWLEDGED`, `RETRANSMIT_QUEUED`.

Transitions:

| From | Trigger | To |
|---|---|---|
| — | block presented to the learner | DELIVERED |
| DELIVERED | first graded learner evidence received | ACKNOWLEDGED |
| DELIVERED | acknowledgement window lapses, no evidence | RETRANSMIT_QUEUED |
| RETRANSMIT_QUEUED | block re-delivered (attempts increment) | DELIVERED |
| ACKNOWLEDGED | fireback — a returning error reopens the block | RETRANSMIT_QUEUED |

An acknowledgement is receipt, not mastery; mastery lives on the attainment
axis (`NOT_YET_MET → IN_PRACTICE → AT_LEVEL`, with `REOPENED` on fireback).
The acknowledgement window is a per-entry field (`ack_window_days`), set
deliberately by the delivering programme. Ledger entries carry opaque
metadata only: the student ID token (the record travels by ID; assessment
is blind and no name field exists), block and atom IDs, dates, an attempt
count, and an opaque evidence reference. No learner content ever stands in
the ledger.

## 5. The return specification (RETURN SPEC)

No research request is issued — to any lane, board, survey, or researcher —
without its return specification on its face. A request that does not state
the form of its return is not sent.

Every request carries:

1. **The required fields and shape of the return.** For source-research
   returns, the standing row form is six fields:
   `ITEM · SOURCE · LOCATOR · REPOSITORY · SUBSTANCE · GRADE`.
2. **The empty-and-flagged rule.** A field the researcher cannot supply
   comes back empty and flagged — never invented. An unverifiable locator
   is tagged `[UNVERIFIED - PARAMETRIC ESTIMATE]` or `[NOT SUPPLIED]`.
   A negative result is returned in form (`NONE FOUND`, ITEM field filled)
   and is graded as work.
3. **The form-check consequence.** A return that does not arrive in the
   specified form is graded **raw material**, never placement-ready, and is
   re-requested in form. Placement runs on the bank's keys, tags and
   coupler fields; a return can only arrive placeable if the request
   provided the specification.

## 6. The container files register

Container bodies are registered in a manifest whose `files` register gives,
per file: `id`, `source_container_id`, `kind`, `source_doc_id` (or null,
with the source path on the entry), `path`, `body_chars`, and `body_sha256`.
Entries are completed **by measurement, never by fabrication**; where an
entry's measurement basis differs from the register's original basis, the
method is stated on the entry's face.

## 7. Identity, source records, and packetization

The estate has one canonical Atom identity, governed by its authoritative
catalogue and reconciled indexes. Source-native Atom records are not required
to adopt the lexical-entry JSON field name `atom_id`; for example, the
Markdown Atom profile uses `id`. When a record is packetized, the packet
header's identity reference must equal that source record's `id` exactly.
No alias, generated UUID, prefixed surrogate, or second Skill Node identity
may be introduced to bridge representations.

`canonical/schemas/atomic_skills_bank_entry.schema.json` is the schema for
the structured lexical-entry record shape. Its `atom_id` pattern is scoped to
that lexical-entry namespace and must not be used to invalidate or rewrite
catalogued Markdown Atom IDs. The schema is not, by itself, a schema for all
Markdown Atom files. Each source-native profile must be validated against its
own structural rules, while all profiles reconcile to the same canonical
Atom ID registry.

Packetization is a governed transformation, not a mass frontmatter edit.
Verification hashes, substrate locators, prerequisite edges, routing
pointers, priority classifications, review dates, and reviewer identities
must be measured or evidenced from authoritative sources. They must never be
fabricated from prose or filled with guessed defaults. Missing values remain
explicit exceptions and block packet release. A packet may be released only
after its identity, payload hash, downward provenance, dependencies, sequence
and priority have passed deterministic checks.

## 8. What this specification is not

This specification publishes the *shape* of the block, not the concrete.
The bank itself — its records, its substrate bodies, and its working
apparatus — is addressed through the repository's own published faces.
Learner data never appears in any artefact built to this specification;
across every tier, learner material crosses as hashed metadata only.
