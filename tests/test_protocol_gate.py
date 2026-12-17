from __future__ import annotations

import copy
import json
from pathlib import Path

import pytest
import yaml

from scripts.validation.protocol_gate import (
    collect_source_records,
    git_blob_sha1,
    is_active_eligible,
    load_manifest,
    validate_inventory,
)

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "governance/protocol_quarantine_manifest.json"


def test_manifest_resolves_all_real_fused_ids_and_source_hashes():
    manifest = load_manifest(MANIFEST_PATH)
    records = collect_source_records(ROOT / "atoms")
    result = validate_inventory(records, manifest)
    assert result["passed"], result["violations"]
    assert result["total_inventory"] == 368
    assert result["fused_count"] == 14
    assert result["quarantined_count"] == 14
    assert result["active_eligible_count"] == 354


def test_source_records_are_not_mutated_by_collection_or_gate():
    manifest = load_manifest(MANIFEST_PATH)
    records = collect_source_records(ROOT / "atoms")
    before = copy.deepcopy(records)
    validate_inventory(records, manifest)
    assert records == before


def test_every_fused_source_id_has_exactly_one_manifest_entry():
    manifest = load_manifest(MANIFEST_PATH)
    records = collect_source_records(ROOT / "atoms")
    fused_ids = {r["id"] for r in records if r["separation"].startswith("FUSED")}
    assert fused_ids == set(manifest["by_id"])
    assert len(fused_ids) == 14


def test_no_fused_record_can_enter_active_pool_even_if_status_is_changed():
    record = {"id": "X", "separation": "FUSED-EXEMPLAR"}
    manifest = {"X": {"protocol_status": "QUARANTINED"}}
    eligible, reason = is_active_eligible(record, manifest)
    assert not eligible
    assert reason == "quarantined:QUARANTINED"


def test_unlisted_fused_record_fails_closed():
    record = {"id": "UNLISTED", "separation": "FUSED-EXEMPLAR"}
    eligible, reason = is_active_eligible(record, {})
    assert not eligible
    assert reason == "fused_without_manifest_entry:UNLISTED"


def test_manifest_duplicate_ids_rejected(tmp_path):
    raw = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    raw["records"].append(raw["records"][0])
    path = tmp_path / "manifest.json"
    path.write_text(json.dumps(raw), encoding="utf-8")
    with pytest.raises(ValueError, match="Duplicate manifest atom_id"):
        load_manifest(path)


def test_source_bytes_are_unchanged_by_gate():
    manifest = load_manifest(MANIFEST_PATH)
    records = collect_source_records(ROOT / "atoms")
    before = {}
    for entry in manifest["by_id"].values():
        p = ROOT / entry["source_path"]
        before[entry["atom_id"]] = git_blob_sha1(p.read_bytes())
    validate_inventory(records, manifest)
    after = {
        atom_id: git_blob_sha1((ROOT / manifest["by_id"][atom_id]["source_path"]).read_bytes())
        for atom_id in before
    }
    assert before == after
