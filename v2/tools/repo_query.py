#!/usr/bin/env python3
"""Deterministic, read-only search of the tracked Git tree at a pinned commit.

This tool searches only the repository tree. It does not access Drive, local
untracked files, connected apps, learner stores, or private source libraries.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import PurePosixPath
from typing import Any

TEXT_SUFFIXES = {
    ".md", ".markdown", ".txt", ".rst", ".py", ".js", ".ts", ".tsx",
    ".json", ".yaml", ".yml", ".toml", ".ini", ".cfg", ".csv", ".xml",
    ".html", ".htm", ".css", ".scss", ".sh", ".sql", ".tex",
}
EXCLUDED_SEGMENTS = {
    "learner", "learners", "student", "students", "student-records", "student_records",
    "voice", "voices", "recordings", "voice-recordings", "voice_recordings", "private", "secrets",
    "credentials", "assessment-evidence", "assessment_evidence",
}
EXCLUDED_NAMES = {
    ".env", ".env.local", "id_rsa", "id_ed25519", "credentials.json",
}


def git(*args: str, data: bytes | None = None) -> bytes:
    try:
        return subprocess.check_output(
            ["git", *args], input=data, stderr=subprocess.PIPE
        )
    except subprocess.CalledProcessError as exc:
        detail = exc.stderr.decode("utf-8", "replace").strip()
        raise RuntimeError(f"git {' '.join(args)} failed: {detail}") from exc


def excluded_reason(path: str) -> str | None:
    p = PurePosixPath(path)
    lowered = {part.casefold() for part in p.parts}
    if lowered & EXCLUDED_SEGMENTS:
        return "protected_path_segment"
    if p.name.casefold() in EXCLUDED_NAMES:
        return "sensitive_filename"
    if p.name.casefold().startswith(".env."):
        return "sensitive_filename"
    if p.suffix.casefold() in {".pem", ".key", ".p12", ".pfx"}:
        return "sensitive_key_file"
    return None


def parse_tree(raw: bytes) -> list[tuple[str, str, str]]:
    rows = []
    for entry in raw.split(b"\0"):
        if not entry:
            continue
        meta, path = entry.split(b"\t", 1)
        mode, kind, oid = meta.decode("ascii").split()
        if kind == "blob":
            rows.append((oid, path.decode("utf-8", "surrogateescape"), mode))
    return rows


def search_tree(commit: str, query: str | None, path_filter: str | None,
                suffix_filter: str | None) -> dict[str, Any]:
    branch = git("branch", "--show-current").decode().strip() or "(detached)"
    resolved = git("rev-parse", commit).decode().strip()
    tree = parse_tree(git("ls-tree", "-r", "-z", "--full-tree", resolved))
    result = {
        "repository": git("config", "--get", "remote.origin.url").decode().strip(),
        "branch_at_execution": branch,
        "commit": resolved,
        "scope": "tracked Git blobs at the resolved commit only",
        "query": query,
        "path_filter": path_filter,
        "suffix_filter": suffix_filter,
        "counts": {"tracked": len(tree), "excluded": 0, "binary_or_unsupported": 0,
                   "searched_text": 0, "filtered_out": 0, "matches": 0},
        "excluded": [],
        "unsupported": [],
        "results": [],
    }
    needle = query.casefold() if query else None
    for oid, path, mode in tree:
        reason = excluded_reason(path)
        if reason:
            result["counts"]["excluded"] += 1
            result["excluded"].append({"path": path, "reason": reason})
            continue
        if path_filter and path_filter.casefold() not in path.casefold():
            result["counts"]["filtered_out"] += 1
            continue
        suffix = PurePosixPath(path).suffix.casefold()
        if suffix_filter and suffix != suffix_filter.casefold():
            result["counts"]["filtered_out"] += 1
            continue
        if suffix not in TEXT_SUFFIXES:
            result["counts"]["binary_or_unsupported"] += 1
            result["unsupported"].append({"path": path, "blob": oid, "reason": "unsupported_extension"})
            continue
        raw = git("cat-file", "blob", oid)
        if b"\0" in raw:
            result["counts"]["binary_or_unsupported"] += 1
            result["unsupported"].append({"path": path, "blob": oid, "reason": "binary_content"})
            continue
        result["counts"]["searched_text"] += 1
        text = raw.decode("utf-8", "replace")
        record = {
            "path": path,
            "blob": oid,
            "sha256": hashlib.sha256(raw).hexdigest(),
            "bytes": len(raw),
            "suffix": suffix,
        }
        if needle is None:
            result["results"].append(record)
            continue
        matching_lines = [
            {"line": number, "text": line[:500]}
            for number, line in enumerate(text.splitlines(), 1)
            if needle in line.casefold()
        ]
        if matching_lines:
            record["matching_lines"] = matching_lines[:100]
            result["results"].append(record)
    result["counts"]["matches"] = len(result["results"])
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--commit", default="HEAD", help="commit, tag or ref; resolved before reading")
    parser.add_argument("--query", help="case-insensitive substring within a single line")
    parser.add_argument("--path", dest="path_filter", help="case-insensitive path substring")
    parser.add_argument("--suffix", help="file suffix filter, e.g. .md")
    parser.add_argument("--json", action="store_true", help="emit complete JSON report")
    args = parser.parse_args()
    try:
        report = search_tree(args.commit, args.query, args.path_filter, args.suffix)
    except RuntimeError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        c = report["counts"]
        print(f"Repository: {report['repository']}")
        print(f"Branch: {report['branch_at_execution']}")
        print(f"Commit: {report['commit']}")
        print(f"Scope: {report['scope']}")
        print(f"Tracked: {c['tracked']} | excluded: {c['excluded']} | unsupported/binary: {c['binary_or_unsupported']} | filtered out: {c['filtered_out']} | searched text: {c['searched_text']} | matches: {c['matches']}")
        for item in report["results"]:
            print(f"\n{item['path']}  blob={item['blob']}  sha256={item['sha256']}")
            for match in item.get("matching_lines", []):
                print(f"  L{match['line']}: {match['text']}")
        if report["excluded"]:
            print("\nExcluded protected paths:")
            for item in report["excluded"]:
                print(f"  {item['path']} [{item['reason']}]")
        if report["unsupported"]:
            print("\nNot searched (unsupported/binary):")
            for item in report["unsupported"]:
                print(f"  {item['path']} [{item['reason']}]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
