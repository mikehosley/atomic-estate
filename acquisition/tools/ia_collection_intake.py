#!/usr/bin/env python3
"""Private Internet Archive intake: preserve item metadata, scans/OCR, and hash a tarball.

This utility writes only to the caller-supplied private output directory. It does not
publish source files or create a public USAS manifest. Rights review remains separate.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import tarfile
import posixpath
import time
import urllib.error
import urllib.parse
import urllib.request

USER_AGENT = "AtomicEstate-USAS001-ResearchIntake/1.0 (metadata-preserving educational archive)"
ALLOWED_FORMATS = {
    "pdf", "text pdf", "djvutxt", "djvu xml", "scandata", "marc", "marc xml",
    "metadata", "abbyy gz", "epub", "full text"
}


def request_bytes(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=90) as response:
        return response.read()


def select_files(metadata: dict) -> list[dict]:
    selected = []
    for entry in metadata.get("files", []):
        name = entry.get("name", "")
        fmt = str(entry.get("format", "")).strip().lower()
        lower = name.lower()
        if fmt in ALLOWED_FORMATS or lower.endswith((
            "_djvu.txt", "_djvu.xml", "_scandata.xml", "_marc.xml",
            "_meta.xml", "_abbyy.gz", ".pdf", ".epub"
        )):
            if entry.get("source") == "original" or lower.endswith((
                "_djvu.txt", "_djvu.xml", "_scandata.xml", "_marc.xml",
                "_meta.xml", "_abbyy.gz"
            )):
                selected.append(entry)
    # Preserve all eligible candidates, not merely one arbitrary PDF.
    return sorted({item["name"]: item for item in selected}.values(), key=lambda x: x["name"])


def sha256_file(path: pathlib.Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--collection", required=True)
    parser.add_argument("--items", nargs="+", required=True)
    parser.add_argument("--output", type=pathlib.Path, required=True)
    parser.add_argument("--pause-seconds", type=float, default=1.0)
    args = parser.parse_args()

    if args.output.exists() and any(args.output.iterdir()):
        parser.error(f"output directory must be new or empty: {args.output}")
    args.output.mkdir(parents=True, exist_ok=True)
    staging = args.output / f"{args.collection}.staging"
    staging.mkdir()

    intake = {
        "collection_id": args.collection,
        "intake_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "items": []
    }

    for identifier in args.items:
        item_dir = staging / identifier
        item_dir.mkdir()
        metadata_url = f"https://archive.org/metadata/{urllib.parse.quote(identifier)}"
        metadata_bytes = request_bytes(metadata_url)
        metadata = json.loads(metadata_bytes.decode("utf-8"))
        if metadata.get("metadata", {}).get("identifier") != identifier:
            raise RuntimeError(f"Internet Archive returned mismatched metadata for {identifier}")
        (item_dir / "internet-archive-metadata.json").write_bytes(metadata_bytes)

        selected = select_files(metadata)
        if not selected:
            raise RuntimeError(f"No eligible original scan/OCR/index files found for {identifier}")
        downloaded = []
        for file_entry in selected:
            name = file_entry["name"]
            encoded = urllib.parse.quote(name, safe="/")
            url = f"https://archive.org/download/{urllib.parse.quote(identifier)}/{encoded}"
            payload = request_bytes(url)
            # Preserve the source archive's internal directory structure. Reject
            # absolute paths and traversal components before writing any bytes.
            normalized = posixpath.normpath(name)
            if normalized.startswith("/") or normalized == ".." or normalized.startswith("../"):
                raise RuntimeError(f"Unsafe archive member path for {identifier}: {name!r}")
            destination = item_dir.joinpath(*pathlib.PurePosixPath(normalized).parts)
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(payload)
            downloaded.append({
                "name": name,
                "format": file_entry.get("format"),
                "size_bytes": len(payload),
                "sha256": sha256_file(destination),
                "source_url": url
            })
            time.sleep(args.pause_seconds)

        intake["items"].append({
            "identifier": identifier,
            "metadata_url": metadata_url,
            "title": metadata.get("metadata", {}).get("title"),
            "creator": metadata.get("metadata", {}).get("creator"),
            "date": metadata.get("metadata", {}).get("date"),
            "files": downloaded
        })
        time.sleep(args.pause_seconds)

    summary_path = staging / "private-intake-summary.json"
    summary_path.write_text(json.dumps(intake, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    archive_path = args.output / f"{args.collection}.tar.gz"
    with tarfile.open(archive_path, "w:gz", format=tarfile.PAX_FORMAT) as archive:
        archive.add(staging, arcname=args.collection, recursive=True)

    result = {
        "collection_id": args.collection,
        "archive_file": archive_path.name,
        "archive_size_bytes": archive_path.stat().st_size,
        "sha256": sha256_file(archive_path),
        "hash_scope": "archive_bytes",
        "private_intake_summary": str(summary_path),
        "item_count": len(intake["items"])
    }
    (args.output / f"{args.collection}.private-intake-result.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
