"""Create immutable substrate snapshots and deterministic source anchors."""
from __future__ import annotations
import hashlib, json, shutil
from datetime import datetime, timezone
from pathlib import Path

ALPHABET = "0123456789ABCDEFGHJKMNPQRSTVWXYZ"

def stable_id(prefix: str, value: str) -> str:
    number = int.from_bytes(hashlib.sha256(value.encode("utf-8")).digest()[:16], "big")
    chars = []
    for _ in range(26):
        chars.append(ALPHABET[number & 31])
        number >>= 5
    return prefix + "_" + "".join(reversed(chars))

def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def register_volume(source: Path, relative: str, source_digest: str, blocks: list[dict],
                    decision: dict, output_root: Path) -> tuple[dict, list[dict], list[dict]]:
    """Snapshot a rights-cleared volume and return substrate, anchors, and block records."""
    raw = source.read_bytes()
    if sha256(raw) != source_digest:
        raise ValueError("source changed between inventory and snapshot")
    snapshot = output_root / "substrates" / "sha256" / (source_digest + source.suffix.lower())
    snapshot.parent.mkdir(parents=True, exist_ok=True)
    if snapshot.exists():
        if sha256(snapshot.read_bytes()) != source_digest:
            raise ValueError("existing immutable snapshot path has mismatched content")
    else:
        shutil.copyfile(source, snapshot)
    substrate_id = stable_id("sub", source_digest + ":" + relative)
    publication_id = stable_id("pub", relative)
    now = datetime.now(timezone.utc).isoformat()
    rights_status = decision.get("rights_status", "licensed_internal")
    if rights_status not in {"public_domain", "open_license", "licensed_internal", "restricted"}:
        raise ValueError("rights_status must be an explicit recognized registry value")
    page_count = max([int(b.get("location", {}).get("page", 1)) for b in blocks] or [1])
    substrate = {
        "substrate_id": substrate_id, "publication_id": publication_id,
        "title": source.stem, "source_type": decision.get("source_type", "other"),
        "edition_label": decision.get("edition_label", "source snapshot " + source_digest[:12]),
        "publisher_or_authority": decision.get("publisher_or_authority", "unspecified"),
        "sha256": source_digest, "storage_uri": snapshot.resolve().as_uri(),
        "media_type": decision.get("media_type", "application/octet-stream"),
        "page_count": page_count, "rights_status": rights_status,
        "ingested_at": now, "source_metadata": {"source_relative_path": relative,
        "rights_decision_id": decision["decision_id"], "judge_id": decision["judge_id"],
        "rights_conditions": decision.get("conditions", [])}
    }
    anchors, records = [], []
    extraction_parts = []
    cursor = 0
    for block in blocks:
        text = block["text"]
        text_hash = sha256(text.encode("utf-8"))
        sequence = int(block["sequence"])
        loc = dict(block.get("location", {}))
        separator = "\n\n" if extraction_parts else ""
        cursor += len(separator.encode("utf-8"))
        start_offset = cursor
        end_offset = start_offset + len(text.encode("utf-8"))
        extraction_parts.append(text)
        cursor = end_offset
        location = {"extraction_sequence": sequence, "char_offset_start": start_offset, "char_offset_end": end_offset}
        if "page" in loc:
            location.update({"page_start": loc["page"], "page_end": loc["page"]})
        if "section_path" in loc:
            location["section_path"] = loc["section_path"]
        if "paragraph_index" in loc:
            location["paragraph_index"] = loc["paragraph_index"]
        if any(k in loc for k in ("table_index", "row_index", "column_index")):
            location["table"] = {
                "table_index": loc.get("table_index", 0),
                "row_index": loc.get("row_index", 0),
                "col_index": loc.get("column_index", 0)}
        if "shape_index" in loc:
            location["shape_index"] = loc["shape_index"]
        anchor_id = stable_id("anc", substrate_id + ":" + str(sequence) + ":" + text_hash)
        anchor = {
            "anchor_id": anchor_id, "substrate_id": substrate_id,
            "substrate_sha256": source_digest, "location": location,
            "offset_basis": "normalized_utf8_v1",
            "extraction_method": block.get("extraction_method", "unknown"),
            "text_sha256": text_hash,
            "extractor_artifact": {"tool": "atomic-estate-substrate-extractors",
                "version": "0.2.0", "artifact_uri": "https://github.com/mikehosley/atomic-estate/tree/v2-accretive-content-aggregation/v2/tools/substrate_extractors.py"},
            "created_at": now}
        anchors.append(anchor)
        records.append({"anchor_id": anchor_id, "substrate_id": substrate_id,
            "source_path": relative, "source_sha256": source_digest,
            "sequence": sequence, "location": loc, "extraction_method": block.get("extraction_method"),
            "text": text, "text_sha256": text_hash})
    extraction_file = output_root / "extractions" / (substrate_id + ".txt")
    extraction_file.parent.mkdir(parents=True, exist_ok=True)
    extraction_file.write_text("\n\n".join(extraction_parts), encoding="utf-8")
    extraction_uri = extraction_file.resolve().as_uri()
    for anchor in anchors:
        anchor["extraction_artifact_uri"] = extraction_uri
    return substrate, anchors, records

def write_registry(output_root: Path, substrates: list[dict], anchors: list[dict], blocks: list[dict]) -> None:
    registry = output_root / "registry"
    registry.mkdir(parents=True, exist_ok=True)
    (registry / "substrates.json").write_text(json.dumps(substrates, ensure_ascii=False, indent=2), encoding="utf-8")
    (registry / "anchors.json").write_text(json.dumps(anchors, ensure_ascii=False, indent=2), encoding="utf-8")
    (registry / "extracted-blocks.json").write_text(json.dumps(blocks, ensure_ascii=False, indent=2), encoding="utf-8")
