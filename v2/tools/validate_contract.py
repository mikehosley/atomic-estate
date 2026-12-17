#!/usr/bin/env python3
"""Read-only validator for the Atomic Estate V2 contract and optional data slice.

Install: python -m pip install -r v2/requirements-dev.txt
Contract-only check: python v2/tools/validate_contract.py --contracts-only
Data check: python v2/tools/validate_contract.py
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict, deque
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator, FormatChecker


ROOT = Path(__file__).resolve().parents[2]
SCHEMA_DIR = ROOT / "v2" / "schemas"
REGISTRY_PATH = ROOT / "v2" / "registries" / "relationships.registry.json"
DATA_ROOT = ROOT / "v2" / "data"
NATIVE_INDEX_PATH = ROOT / "v2" / "adapters" / "native-entity-index.json"

SCHEMA_FILES = [
    "substrate.schema.json",
    "anchor.schema.json",
    "instructional_atom.schema.json",
    "edge.schema.json",
    "manifest.schema.json",
    "native-entity-index.schema.json",
    "curriculum_standard.schema.json",
    "curriculum-overlay.schema.json",
]

DATA_DIRS = {
    "substrate": ("substrates", "substrate_id"),
    "anchor": ("anchors", "anchor_id"),
    "atom": ("atoms", "atom_id"),
    "standard": ("standards", "standard_id"),
    "overlay": ("overlays", "relationship_id"),
    "scope": ("scopes", "scope_id"),
    "manifest": ("manifests", "manifest_id"),
    "edge": ("edges", "edge_id"),
    "student_component": ("student_components", "component_id"),
    "assessment_evidence": ("assessment_evidence", "evidence_id"),
    "audit_record": ("audit_records", "audit_id"),
}


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def report(errors: list[str], message: str) -> None:
    errors.append(message)
    print(f"ERROR: {message}")


def load_native_index(errors: list[str]) -> dict[str, set[str]]:
    if not NATIVE_INDEX_PATH.exists():
        return {"canonical_atom": set(), "native_standard": set()}
    try:
        data = load_json(NATIVE_INDEX_PATH)
        index_schema = load_json(SCHEMA_DIR / "native-entity-index.schema.json")
        Draft202012Validator(index_schema, format_checker=FormatChecker()).validate(data)
        return {
            "canonical_atom": set(data.get("canonical_atom_ids", [])),
            "native_standard": set(data.get("native_standard_ids", [])),
        }
    except Exception as exc:  # malformed adapter index is a hard failure
        report(errors, f"cannot read native entity index: {exc}")
        return {"canonical_atom": set(), "native_standard": set()}


def validate_contract(errors: list[str]) -> tuple[dict[str, dict], dict]:
    schemas: dict[str, dict] = {}
    for filename in SCHEMA_FILES:
        path = SCHEMA_DIR / filename
        if not path.exists():
            report(errors, f"missing schema: {path.relative_to(ROOT)}")
            continue
        try:
            schema = load_json(path)
            Draft202012Validator.check_schema(schema)
            schemas[filename] = schema
            print(f"SCHEMA OK: {path.relative_to(ROOT)}")
        except Exception as exc:
            report(errors, f"invalid schema {filename}: {exc}")

    if not REGISTRY_PATH.exists():
        report(errors, "missing relationships registry")
        return schemas, {}

    try:
        registry = load_json(REGISTRY_PATH)
        rows = registry["relationships"]
        seen: set[tuple] = set()
        for row in rows:
            for source_type in row["source_types"]:
                for target_type in row["target_types"]:
                    key = (row["joint_type"], source_type, target_type)
                    if key in seen:
                        report(errors, f"duplicate relationship compatibility row: {key}")
                    seen.add(key)
        edge_schema = schemas.get("edge.schema.json", {})
        declared = set(edge_schema.get("properties", {}).get("joint_type", {}).get("enum", []))
        registered = {row["joint_type"] for row in rows}
        for name in sorted(registered - declared):
            report(errors, f"registry joint_type absent from edge schema: {name}")
        for name in sorted(declared - registered):
            report(errors, f"edge schema joint_type absent from registry: {name}")
        print(f"REGISTRY OK: {len(rows)} compatibility rows")
        return schemas, registry
    except Exception as exc:
        report(errors, f"invalid relationships registry: {exc}")
        return schemas, {}


def scan_records(data_root: Path, errors: list[str]) -> tuple[dict[str, set[str]], dict[str, list[dict]]]:
    ids: dict[str, set[str]] = defaultdict(set)
    records: dict[str, list[dict]] = defaultdict(list)

    for entity_type, (directory, id_field) in DATA_DIRS.items():
        folder = data_root / directory
        if not folder.exists():
            continue
        for path in sorted(folder.rglob("*.json")):
            try:
                record = load_json(path)
                record_id = record.get(id_field)
                if not isinstance(record_id, str) or not record_id:
                    report(errors, f"{path.relative_to(ROOT)} missing {id_field}")
                    continue
                if record_id in ids[entity_type]:
                    report(errors, f"duplicate {entity_type} ID: {record_id}")
                ids[entity_type].add(record_id)
                records[entity_type].append(record)
            except Exception as exc:
                report(errors, f"cannot parse {path.relative_to(ROOT)}: {exc}")

    return ids, records


def check_dag(edges: list[dict], relationship_rows: list[dict], errors: list[str]) -> None:
    dag_types = {row["joint_type"] for row in relationship_rows if row.get("cycle_check")}
    for joint_type in sorted(dag_types):
        adjacency: dict[str, set[str]] = defaultdict(set)
        indegree: dict[str, int] = defaultdict(int)
        nodes: set[str] = set()
        for edge in edges:
            if edge.get("joint_type") != joint_type:
                continue
            source = edge["source"]
            target = edge["target"]
            a = f'{source["entity_type"]}:{source["id"]}'
            b = f'{target["entity_type"]}:{target["id"]}'
            nodes.update((a, b))
            if b not in adjacency[a]:
                adjacency[a].add(b)
                indegree[b] += 1
                indegree.setdefault(a, 0)
        queue = deque(node for node in nodes if indegree[node] == 0)
        visited = 0
        while queue:
            node = queue.popleft()
            visited += 1
            for neighbor in adjacency[node]:
                indegree[neighbor] -= 1
                if indegree[neighbor] == 0:
                    queue.append(neighbor)
        if visited != len(nodes):
            report(errors, f"cycle detected in {joint_type} graph")


def validate_data(schemas: dict[str, dict], registry: dict, data_root: Path, errors: list[str]) -> None:
    ids, records = scan_records(data_root, errors)
    native = load_native_index(errors)
    for key, values in native.items():
        ids[key].update(values)

    format_checker = FormatChecker()
    schema_for = {
        "substrates": schemas.get("substrate.schema.json"),
        "anchors": schemas.get("anchor.schema.json"),
        "atoms": schemas.get("instructional_atom.schema.json"),
        "edges": schemas.get("edge.schema.json"),
        "manifests": schemas.get("manifest.schema.json"),
        "standards": schemas.get("curriculum_standard.schema.json"),
        "overlays": schemas.get("curriculum-overlay.schema.json"),
    }
    for folder_name, schema in schema_for.items():
        folder = data_root / folder_name
        if schema is None or not folder.exists():
            continue
        validator = Draft202012Validator(schema, format_checker=format_checker)
        for path in sorted(folder.rglob("*.json")):
            try:
                instance = load_json(path)
                for issue in validator.iter_errors(instance):
                    report(errors, f"{path.relative_to(ROOT)}: {issue.message}")
            except Exception as exc:
                report(errors, f"cannot validate {path.relative_to(ROOT)}: {exc}")

    for anchor in records["anchor"]:
        substrate_id = anchor.get("substrate_id")
        if substrate_id not in ids["substrate"]:
            report(errors, f'anchor {anchor.get("anchor_id")} has unresolved substrate {substrate_id}')
        else:
            substrate = next((r for r in records["substrate"] if r.get("substrate_id") == substrate_id), None)
            if substrate and anchor.get("substrate_sha256") != substrate.get("sha256"):
                report(errors, f'anchor {anchor.get("anchor_id")} substrate hash does not match its substrate record')
        location = anchor.get("location", {})
        if location.get("page_start", 0) > location.get("page_end", 0):
            report(errors, f'anchor {anchor.get("anchor_id")} page_start exceeds page_end')
        if location.get("char_offset_start") is not None and location.get("char_offset_end") is not None:
            if location["char_offset_start"] >= location["char_offset_end"]:
                report(errors, f'anchor {anchor.get("anchor_id")} has invalid character span')

    for atom in records["atom"]:
        for provenance in atom.get("provenance_refs", []):
            anchor_id = provenance.get("anchor_id")
            if anchor_id not in ids["anchor"]:
                report(errors, f'atom {atom.get("atom_id")} has unresolved anchor {anchor_id}')
            span = provenance.get("sub_span", {})
            if span.get("char_offset_start", 0) >= span.get("char_offset_end", 0):
                report(errors, f'atom {atom.get("atom_id")} has invalid sub_span')
            if span.get("text_sha256") != atom.get("content", {}).get("text_sha256"):
                report(errors, f'atom {atom.get("atom_id")} content hash differs from provenance sub_span hash')

    relationship_rows = registry.get("relationships", [])
    edges = records["edge"]
    symmetric_seen: set[tuple] = set()
    for edge in edges:
        source = edge.get("source", {})
        target = edge.get("target", {})
        joint = edge.get("joint_type")
        matches = [
            row for row in relationship_rows
            if row.get("joint_type") == joint
            and source.get("entity_type") in row.get("source_types", [])
            and target.get("entity_type") in row.get("target_types", [])
        ]
        if len(matches) != 1:
            report(errors, f'edge {edge.get("edge_id")} has {len(matches)} compatible registry rows for {joint}')
        for endpoint in (source, target):
            entity_type = endpoint.get("entity_type")
            entity_id = endpoint.get("id")
            if entity_id not in ids.get(entity_type, set()):
                report(errors, f'edge {edge.get("edge_id")} has unresolved {entity_type} endpoint {entity_id}')
        if matches and matches[0].get("symmetric"):
            left = f'{source.get("entity_type")}:{source.get("id")}'
            right = f'{target.get("entity_type")}:{target.get("id")}'
            if left >= right:
                report(errors, f'edge {edge.get("edge_id")} violates canonical symmetric endpoint order')
            key = (joint, min(left, right), max(left, right))
            if key in symmetric_seen:
                report(errors, f'duplicate symmetric edge: {key}')
            symmetric_seen.add(key)

    for substrate in records["substrate"]:
        supersedes = substrate.get("supersedes_substrate_id")
        if supersedes and supersedes not in ids["substrate"]:
            report(errors, f'substrate {substrate.get("substrate_id")} supersedes unresolved snapshot {supersedes}')

    for manifest in records["manifest"]:
        sequences = [item.get("sequence") for item in manifest.get("items", [])]
        if len(sequences) != len(set(sequences)):
            report(errors, f'manifest {manifest.get("manifest_id")} has duplicate item sequence numbers')
        for item in manifest.get("items", []):
            if item.get("atom_id"):
                if item["atom_id"] not in ids["atom"] and item["atom_id"] not in ids["canonical_atom"]:
                    report(errors, f'manifest {manifest.get("manifest_id")} has unresolved atom {item["atom_id"]}')
            elif item.get("entity_type") and item.get("entity_id") not in ids.get(item["entity_type"], set()):
                report(errors, f'manifest {manifest.get("manifest_id")} has unresolved {item["entity_type"]} {item.get("entity_id")}')

    check_dag(edges, relationship_rows, errors)
    print(f"DATA SCAN: {sum(len(v) for v in records.values())} records across {len(records)} record types")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--contracts-only", action="store_true", help="validate schemas and relationship registry only")
    parser.add_argument("--data-root", type=Path, default=DATA_ROOT, help="root containing V2 data directories")
    args = parser.parse_args()

    errors: list[str] = []
    schemas, registry = validate_contract(errors)
    if not args.contracts_only and registry:
        validate_data(schemas, registry, args.data_root, errors)

    if errors:
        print(f"FAILED: {len(errors)} error(s)")
        return 1
    print("PASS: V2 contract checks completed; no errors found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
