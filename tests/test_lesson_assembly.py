from __future__ import annotations

import copy
from pathlib import Path

import pytest

from scripts.assembly.assemble_lesson import (
    LessonAssemblyBlocked,
    assemble_lesson_packet,
)
from scripts.validation.protocol_gate import (
    assert_active_pool_purity,
    collect_source_records,
    load_manifest,
)

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "governance/protocol_quarantine_manifest.json"


@pytest.fixture()
def real_inventory_and_manifest():
    inventory = collect_source_records(ROOT / "atoms")
    manifest = load_manifest(MANIFEST_PATH)
    return inventory, manifest


def test_quarantined_request_fails_without_packet(real_inventory_and_manifest):
    inventory, manifest = real_inventory_and_manifest
    before = copy.deepcopy(inventory)
    with pytest.raises(LessonAssemblyBlocked, match="WA3ELAP2"):
        assemble_lesson_packet(
            ["WA1ELAP1", "WA3ELAP2"], inventory, manifest, "TEST-QUARANTINE"
        )
    assert inventory == before


def test_active_only_request_emits_provenanced_draft_packet(real_inventory_and_manifest):
    inventory, manifest = real_inventory_and_manifest
    active_ids = [
        record["id"] for record in inventory
        if record["separation"] not in {"FUSED-EXEMPLAR", "FUSED-STATEMENT"}
    ][:2]
    packet = assemble_lesson_packet(
        active_ids, inventory, manifest, "TEST-ACTIVE"
    )
    telemetry = packet["gate_telemetry"]
    assert packet["packet_status"] == "DRAFT_NOT_FOR_CLASSROOM_RELEASE"
    assert telemetry["gate_run_passed"] is True
    assert telemetry["manifest_version"] == "1.0.0"
    assert telemetry["source_inventory_count"] == 368
    assert telemetry["active_eligible_count"] == 354
    assert telemetry["quarantined_count"] == 14
    assert set(telemetry["excluded_ids"]) == set(manifest["by_id"])
    assert packet["selected_atom_ids"] == active_ids
    for item in packet["atoms"]:
        assert item["provenance"]["source_path"]
        assert len(item["provenance"]["source_git_blob_sha1"]) == 40
        assert item["provenance"]["catalogue_source"]


def test_unknown_atom_id_fails_closed(real_inventory_and_manifest):
    inventory, manifest = real_inventory_and_manifest
    with pytest.raises(KeyError, match="DOES_NOT_EXIST"):
        assemble_lesson_packet(
            ["DOES_NOT_EXIST"], inventory, manifest, "TEST-UNKNOWN"
        )


def test_fused_atom_is_never_eligible_even_if_manifest_is_tampered(real_inventory_and_manifest):
    inventory, manifest = real_inventory_and_manifest
    fused = next(record for record in inventory if record["id"] == "WA3ELAP2")
    tampered_manifest = copy.deepcopy(manifest["by_id"])
    tampered_manifest["WA3ELAP2"]["protocol_status"] = "ACTIVE_ELIGIBLE"
    with pytest.raises(AssertionError, match="WA3ELAP2"):
        assert_active_pool_purity([fused], tampered_manifest)


def test_duplicate_or_empty_requests_are_rejected(real_inventory_and_manifest):
    inventory, manifest = real_inventory_and_manifest
    with pytest.raises(ValueError, match="Duplicate"):
        assemble_lesson_packet(
            ["WA1ELAP1", "WA1ELAP1"], inventory, manifest, "TEST-DUPLICATE"
        )
    with pytest.raises(ValueError, match="At least one"):
        assemble_lesson_packet([], inventory, manifest, "TEST-EMPTY")


def test_failed_full_inventory_gate_blocks_assembly(real_inventory_and_manifest):
    inventory, manifest = real_inventory_and_manifest
    broken_inventory = copy.deepcopy(inventory)
    broken_inventory[0]["id"] = "TAMPERED_ID"
    with pytest.raises(LessonAssemblyBlocked, match="Protocol gate failed"):
        assemble_lesson_packet(
            ["WA1ELAP1"], broken_inventory, manifest, "TEST-BROKEN-GATE"
        )
