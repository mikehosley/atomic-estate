"""Validate source snapshots, substrate records, anchors, and exact reconstruction."""
from __future__ import annotations
import argparse, hashlib, json, sys
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))

def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def validate(build_root: Path, schema_root: Path) -> list[str]:
    errors = []
    registry = build_root / "registry"
    substrates = load(registry / "substrates.json")
    anchors = load(registry / "anchors.json")
    blocks = load(registry / "extracted-blocks.json")
    substrate_schema = load(schema_root / "substrate.schema.json")
    anchor_schema = load(schema_root / "anchor.schema.json")
    substrate_validator = Draft202012Validator(substrate_schema, format_checker=FormatChecker())
    anchor_validator = Draft202012Validator(anchor_schema, format_checker=FormatChecker())
    substrate_by_id = {}
    for item in substrates:
        for issue in substrate_validator.iter_errors(item):
            errors.append("substrate schema: " + issue.message)
        sid = item.get("substrate_id")
        if sid in substrate_by_id:
            errors.append("duplicate substrate_id: " + str(sid))
        substrate_by_id[sid] = item
        uri = item.get("storage_uri", "")
        if not uri.startswith("file://"):
            errors.append("snapshot URI is not a local file URI: " + str(sid))
        else:
            path = Path(uri[7:])
            if not path.is_file():
                errors.append("snapshot missing: " + str(path))
            elif digest(path.read_bytes()) != item.get("sha256"):
                errors.append("snapshot hash mismatch: " + str(sid))
    block_by_anchor = {}
    for block in blocks:
        aid = block.get("anchor_id")
        if aid in block_by_anchor:
            errors.append("duplicate extracted block anchor_id: " + str(aid))
        block_by_anchor[aid] = block
    seen_anchors = set()
    for anchor in anchors:
        for issue in anchor_validator.iter_errors(anchor):
            errors.append("anchor schema: " + issue.message)
        aid = anchor.get("anchor_id")
        if aid in seen_anchors:
            errors.append("duplicate anchor_id: " + str(aid))
        seen_anchors.add(aid)
        substrate = substrate_by_id.get(anchor.get("substrate_id"))
        if not substrate:
            errors.append("anchor has unresolved substrate: " + str(aid))
            continue
        if anchor.get("substrate_sha256") != substrate.get("sha256"):
            errors.append("anchor/source hash mismatch: " + str(aid))
        block = block_by_anchor.get(aid)
        if not block:
            errors.append("anchor has no extracted block: " + str(aid))
            continue
        if block.get("source_sha256") != substrate.get("sha256"):
            errors.append("block/source hash mismatch: " + str(aid))
        uri = anchor.get("extraction_artifact_uri", "")
        if not uri.startswith("file://"):
            errors.append("anchor extraction artifact URI is not local: " + str(aid))
            continue
        extraction_path = Path(uri[7:])
        if not extraction_path.is_file():
            errors.append("extraction artifact missing: " + str(aid))
            continue
        text = extraction_path.read_text(encoding="utf-8")
        location = anchor.get("location", {})
        start, end = location.get("char_offset_start"), location.get("char_offset_end")
        if not isinstance(start, int) or not isinstance(end, int) or start < 0 or end <= start or end > len(text):
            errors.append("invalid extraction character span: " + str(aid))
            continue
        recovered = text[start:end]
        recovered_hash = digest(recovered.encode("utf-8"))
        if recovered_hash != anchor.get("text_sha256") or recovered_hash != block.get("text_sha256"):
            errors.append("reconstructed text hash mismatch: " + str(aid))
        if recovered != block.get("text"):
            errors.append("reconstructed text differs from extracted block: " + str(aid))
    for aid in block_by_anchor:
        if aid not in seen_anchors:
            errors.append("orphan extracted block: " + str(aid))
    return errors

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build-root", type=Path, required=True)
    parser.add_argument("--schema-root", type=Path, default=Path(__file__).resolve().parents[1] / "schemas")
    args = parser.parse_args()
    errors = validate(args.build_root, args.schema_root)
    if errors:
        print("\n".join("ERROR: " + error for error in errors))
        print("FAILED: " + str(len(errors)) + " registry error(s)")
        return 1
    print("PASS: substrate snapshots, anchors, and reconstructed text verified.")
    return 0

if __name__ == "__main__":
    sys.exit(main())