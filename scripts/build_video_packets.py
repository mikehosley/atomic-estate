#!/usr/bin/env python3
"""Build conservative video-production packets from the Atomic Estate registry.

The engine never invents lesson prose. It assembles traceable occurrence records,
extracts only explicit source statements, and blocks script release when lesson
preambles/bodies or rights evidence are absent.
"""
from __future__ import annotations
import argparse, json, re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "index/senior-lesson-occurrence-registry-2026-12-17.json"

def frontmatter(text: str) -> dict:
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not match:
        return {}
    result = {}
    for line in match.group(1).splitlines():
        m = re.match(r"([A-Za-z0-9_-]+):\s*(.*?)\s*$", line)
        if m:
            result[m.group(1)] = m.group(2).strip().strip('"')
    return result

def extract_statement(text: str) -> str | None:
    m = re.search(r"\*\*Statement\.\*\*\s*(.*?)(?=\n\n\*\*|\n\n#|\Z)", text, re.S)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else None

def build_packets(root: Path, registry_path: Path) -> list[dict]:
    registry = json.loads(registry_path.read_text(encoding="utf-8"))
    grouped = defaultdict(list)
    for row in registry.get("records", []):
        grouped[(row["grade"], row["lesson"])].append(row)
    packets = []
    for (grade, lesson), rows in sorted(grouped.items()):
        rows.sort(key=lambda r: (r.get("kind", ""), r.get("occurrence_id", "")))
        occurrences, missing = [], []
        titles, preambles, bodies = set(), set(), set()
        for row in rows:
            source = root / row["source_path"]
            if not source.is_file():
                missing.append(row["source_path"])
                continue
            raw = source.read_text(encoding="utf-8")
            meta = frontmatter(raw)
            title = re.search(r"\*\*Source / lesson address\.\*\*.*?title:\s*(.*?)(?:\s*\(Unit|\s*·|$)", raw)
            if title:
                titles.add(title.group(1).strip())
            occurrences.append({
                "occurrence_key": row["occurrence_key"],
                "occurrence_id": row["occurrence_id"],
                "kind": row["kind"],
                "disposition": row["disposition"],
                "anchor_id": row.get("anchor_id"),
                "anchor_type": row["anchor_type"],
                "anchor_resolution": row["anchor_resolution"],
                "source_path": row["source_path"],
                "statement": extract_statement(raw),
                "mode": meta.get("mode"),
                "separation": meta.get("separation")
            })
            # Source locations are recorded in the occurrence body, but their
            # targets are not assumed to exist or to be approved.
            for m in re.finditer(r"(?:preamble|body):\s*([^\s]+)", raw):
                target = m.group(1).rstrip(".,;")
                (preambles if "preamble" in m.group(0) else bodies).add(target)
        missing_preambles = sorted(p for p in preambles if not (root / p).is_file())
        missing_bodies = sorted(p for p in bodies if not (root / p).is_file())
        unresolved = sum(1 for x in occurrences if x["anchor_resolution"] != "RESOLVED")
        no_statement = sum(1 for x in occurrences if not x["statement"])
        # Rights are never inferred from curriculum citation or authorship claims.
        gates = {
            "occurrence_sources": "PASS" if occurrences and not missing else "BLOCKED",
            "lesson_preamble": "PASS" if preambles and not missing_preambles else "BLOCKED",
            "lesson_body": "PASS" if bodies and not missing_bodies else "BLOCKED",
            "anchor_resolution": "PASS" if unresolved == 0 else "REVIEW_REQUIRED",
            "statement_capture": "PASS" if no_statement == 0 else "REVIEW_REQUIRED",
            "rights_clearance": "UNRESOLVED"
        }
        production_ready = all(v == "PASS" for v in gates.values())
        packets.append({
            "packet_id": f"{grade}-{lesson.replace('.', '-')}",
            "grade": grade, "lesson": lesson,
            "title": sorted(titles)[0] if len(titles) == 1 else None,
            "source_registry": str(registry_path.relative_to(root)),
            "registry_assembled": registry.get("assembled"),
            "occurrence_count": len(rows),
            "occurrences_loaded": len(occurrences),
            "occurrences": occurrences,
            "source_gaps": {
                "missing_occurrence_files": missing,
                "missing_preambles": missing_preambles,
                "missing_bodies": missing_bodies,
                "unresolved_anchor_count": unresolved,
                "missing_statement_count": no_statement,
                "title_conflict": len(titles) > 1
            },
            "production_gates": gates,
            "status": "VIDEO_PACKET_READY" if production_ready else "BLOCKED_SOURCE_OR_RIGHTS",
            "script_policy": "Do not write lesson narration, examples, quizzes, or answer keys from metadata. Populate only after source lesson content and rights are approved.",
            "script": None, "storyboard": None, "rights_evidence": None
        })
    return packets

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--registry", type=Path, default=None)
    parser.add_argument("--out", type=Path, default=ROOT / "build/video-packets")
    args = parser.parse_args()
    registry = args.registry or (args.root / "index/senior-lesson-occurrence-registry-2026-12-17.json")
    packets = build_packets(args.root, registry)
    args.out.mkdir(parents=True, exist_ok=True)
    for packet in packets:
        (args.out / f"{packet['packet_id']}.json").write_text(
            json.dumps(packet, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    summary = {
        "packet_count": len(packets),
        "by_status": {s: sum(p["status"] == s for p in packets)
                      for s in sorted({p["status"] for p in packets})},
        "occurrence_count": sum(p["occurrence_count"] for p in packets),
        "production_ready_count": sum(p["status"] == "VIDEO_PACKET_READY" for p in packets),
        "warning": "Metadata assembly is not lesson validation, rights clearance, or authorization to publish."
    }
    (args.out / "index.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))

if __name__ == "__main__":
    main()
