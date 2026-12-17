# Atomic Skill Node v2 — validation and publication controls

## Scope
The v2 node schema is additive. It does not replace `canonical/schemas/atomic_skills_bank_entry.schema.json`.
Only YAML documents under `skills-bank/nodes/` are treated as v2 skill nodes. Manifests, overlays, registries and other support YAML belong outside that directory.

## Canonical content hash
1. Parse the YAML document as a mapping.
2. Remove the top-level `content_hash` property.
3. Serialize the remaining object as UTF-8 JSON with Unicode preserved, keys sorted, and separators `,` and `:` (no optional whitespace).
4. SHA-256 the resulting bytes and prefix the lowercase hexadecimal digest with `sha256:`.

Generate or refresh the field with:
```bash
python scripts/validation/hash_skill_node.py skills-bank/nodes/example.yaml
```
Then validate:
```bash
python scripts/validation/validate_skill_nodes.py
```
The helper rewrites YAML formatting while preserving data; review the diff before committing.

## Published-node immutability
A node present on the comparison ref with `status: read_only_published` may not be edited, reformatted, or deleted. CI compares the complete file bytes against the base ref. Corrections require a new node with a new `skill_id`; retain the original record. This is a repository CI gate, not a substitute for GitHub branch protection or repository access control.

For pull requests, CI compares against the PR base commit. For pushes, it compares against the prior commit. Initial branch creation has no prior ref and therefore performs ordinary schema/hash checks only.

## Current limitation
The policy protects files already published on the comparison ref. A new node must not be marked `read_only_published` until its review/publication approval process is complete. GitHub rulesets/required reviews remain an administrative control to configure separately.

## Test coverage
Unit tests cover stable hash calculation, schema acceptance of a structurally valid fixture, and rejection of an unknown field. CI also validates every node file and checks published-file immutability.
