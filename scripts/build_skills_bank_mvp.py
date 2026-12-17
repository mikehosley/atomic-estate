#!/usr/bin/env python3
"""Build the K–12 Masterclass MVP directly from canonical Skills Bank silos.

Inputs are the canonical Atom address registry, canonical atom files, and the
container manifest/files. No parallel skill identity is created. Generated
outputs are reviewable assembly proposals, not publication approvals.
"""
from __future__ import annotations
import argparse, json, re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ATOM_REGISTRY = "index/atom-address-registry-2026-12-17.json"
CONTAINER_MANIFEST = "containers/manifest.json"

def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))

def parse_frontmatter(raw: str) -> dict:
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", raw, re.S)
    if not m:
        return {}
    out = {}
    for line in m.group(1).splitlines():
        x = re.match(r"([A-Za-z0-9_-]+):\s*(.*?)\s*$", line)
        if x:
            out[x.group(1)] = x.group(2).strip().strip('"')
    return out

def markdown_statement(raw: str):
    m = re.search(r"\*\*Statement\.\*\*\s*(.*?)(?=\n\n\*\*|\n\n#|\Z)", raw, re.S)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else None

def atom_payload(root: Path, row: dict) -> dict:
    path = root / row["source_path"]
    base = {
        "atom_id": row.get("atom_id"),
        "source_path": row["source_path"],
        "record_profile": row.get("record_profile"),
        "family": row.get("family"),
        "level": row.get("level"),
        "parent": row.get("parent"),
        "source_exists": path.is_file(),
        "source_statement": None,
        "substance": None,
        "relationships": {},
        "verification": {},
        "source_metadata": {}
    }
    if not path.is_file():
        return base
    if path.suffix == ".json":
        data = read_json(path)
        props = data.get("core_lexical_properties", {})
        header = data.get("packet_header", {})
        stage = data.get("cambridge_k6_mapping", {}).get("stage")
        if stage and not base["level"]:
            base["level"] = stage
        base["source_metadata"] = {"cambridge_stage": stage}
        base["source_statement"] = props.get("verified_definition")
        base["substance"] = {
            "target_lexical_unit": data.get("target_lexical_unit"),
            "linguistic_container_type": data.get("linguistic_container_type"),
            "phonetics": props.get("phonetics"),
            "pragmatic_notes": props.get("pragmatic_notes"),
            "literal_compositional": props.get("literal_compositional")
        }
        base["relationships"] = {
            "front_coupler": data.get("couplers", {}).get("front_coupler"),
            "back_coupler": data.get("couplers", {}).get("back_coupler"),
            "packet_rests_on": header.get("rests_on"),
            "sequence": header.get("sequence")
        }
        base["verification"] = {
            "packet_header_present": bool(header),
            "packet_hash": header.get("verification", {}).get("substance_sha256"),
            "definition_status": data.get("definition_verification", {}).get("status"),
            "citation_status": data.get("citation_verification", {}).get("status")
        }
    else:
        raw = path.read_text(encoding="utf-8")
        fm = parse_frontmatter(raw)
        base["source_statement"] = markdown_statement(raw)
        base["substance"] = {"body": raw.split("---", 2)[-1].strip()}
        base["relationships"] = {
            "parent": fm.get("parent"),
            "mode": fm.get("mode"),
            "mode_basis": fm.get("mode_basis"),
            "separation": fm.get("separation")
        }
        base["verification"] = {
            "mode_basis": fm.get("mode_basis"),
            "separation": fm.get("separation")
        }
        base["source_metadata"] = fm
    return base

def container_payload(root: Path, row: dict) -> dict:
    path = root / row["path"]
    result = dict(row)
    result["source_exists"] = path.is_file()
    result["body"] = None
    result["sections"] = []
    if path.is_file():
        raw = path.read_text(encoding="utf-8")
        result["body"] = raw
        result["sections"] = re.findall(r"^##?\s+(.+)$", raw, re.M)
    return result

def build(root: Path) -> dict:
    atom_index = read_json(root / ATOM_REGISTRY)
    container_index = read_json(root / CONTAINER_MANIFEST)
    groups = defaultdict(list)
    missing_atoms = []
    for row in atom_index.get("records", []):
        payload = atom_payload(root, row)
        if not payload["source_exists"]:
            missing_atoms.append(row["source_path"])
        key = (payload.get("level") or "LEVEL_UNSPECIFIED", payload.get("family") or "FAMILY_UNSPECIFIED")
        groups[key].append(payload)
    container_rows = container_index.get("files", [])
    containers = [container_payload(root, row) for row in container_rows]
    missing_containers = [x["path"] for x in containers if not x["source_exists"]]
    silos = []
    for (level, family), atoms in sorted(groups.items()):
        silos.append({
            "silo_id": re.sub(r"[^A-Za-z0-9]+", "-", f"{level}-{family}").strip("-").upper(),
            "level": level,
            "family": family,
            "atom_count": len(atoms),
            "atoms": sorted(atoms, key=lambda a: a["atom_id"] or a["source_path"])
        })
    conflicts = atom_index.get("identity_conflicts", [])
    summary = {
        "build": "K12-MASTERCLASS-SKILLS-BANK-MVP-0.1",
        "source_date": atom_index.get("assembled"),
        "atom_registry_declared_count": atom_index.get("record_count"),
        "atom_records_loaded": sum(len(s["atoms"]) for s in silos) - len(missing_atoms),
        "atom_source_gaps": len(missing_atoms),
        "silo_count": len(silos),
        "container_manifest_population": container_index.get("population"),
        "container_records_loaded": len(containers) - len(missing_containers),
        "container_source_gaps": len(missing_containers),
        "identity_conflict_count": len(conflicts),
        "rights_state": "UNRESOLVED_UNLESS_SEPARATELY_EVIDENCED",
        "release_state": "MVP_BUILD_ONLY_NOT_FOR_PUBLICATION",
        "rule": "Existing Atom IDs remain canonical. No new skill identity is generated."
    }
    return {
        "summary": summary,
        "silos": silos,
        "containers": containers,
        "identity_conflicts": conflicts,
        "source_gaps": {"atoms": missing_atoms, "containers": missing_containers}
    }

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--root", type=Path, default=ROOT)
    p.add_argument("--out", type=Path, default=ROOT / "build/skills-bank-mvp")
    a = p.parse_args()
    data = build(a.root)
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / "master-index.json").write_text(json.dumps(data["summary"], indent=2) + "\n", encoding="utf-8")
    (a.out / "silos.json").write_text(json.dumps(data["silos"], ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (a.out / "containers.json").write_text(json.dumps(data["containers"], ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (a.out / "identity-conflicts.json").write_text(json.dumps(data["identity_conflicts"], indent=2) + "\n", encoding="utf-8")
    (a.out / "source-gaps.json").write_text(json.dumps(data["source_gaps"], indent=2) + "\n", encoding="utf-8")
    print(json.dumps(data["summary"], indent=2))

if __name__ == "__main__":
    main()
