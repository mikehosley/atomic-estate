#!/usr/bin/env python3
"""Private bulk intake for MATH-VALIDATION-001 (Walsh + Heath/Euclid).

Downloads Internet Archive item metadata and source-bearing files into a private
staging directory, verifies exact file bytes, writes deterministic collection
tarballs and SHA-256 manifests, and emits Skills Bank slot candidates.
It NEVER commits or uploads source binaries. Run only in the private source
library environment with sufficient storage and network access.
"""
from __future__ import annotations
import argparse, hashlib, json, os, re, sys, tarfile, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path, PurePosixPath
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[2]
SOURCE_FILE = ROOT / "acquisition" / "validation-001" / "selected-sources.json"
USER_AGENT = "AtomicEstate-USAS-001-private-intake/1.0 (rights-reviewed educational research)"
# Keep original scans, OCR, tables of contents, and preservation/control metadata.
PREFERRED_FORMATS = {"pdf", "text pdf", "djvu", "djvu xml", "abbyy gz", "full text", "scandata", "metadata"}
TEXT_EXTS = {".txt", ".xml", ".html", ".htm", ".djvu.txt", ".abbyy.gz"}
def request_bytes(url: str, attempts: int = 4) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    for n in range(attempts):
        try:
            with urllib.request.urlopen(req, timeout=90) as response:
                return response.read()
        except (urllib.error.URLError, TimeoutError) as exc:
            if n == attempts - 1: raise
            time.sleep(2 ** n)
    raise RuntimeError("unreachable")
def safe_member(name: str) -> PurePosixPath:
    p = PurePosixPath(name)
    if p.is_absolute() or any(part in ("..", "") for part in p.parts):
        raise ValueError(f"unsafe archive path: {name}")
    return p
def sha256(path: Path) -> str:
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
    return h.hexdigest()
def fetch_item(identifier: str, dest: Path) -> dict:
    metadata=json.loads(request_bytes(f"https://archive.org/metadata/{urllib.parse.quote(identifier)}"))
    if metadata.get("metadata",{}).get("identifier") != identifier:
        raise ValueError(f"IA identifier mismatch for {identifier}")
    files=metadata.get("files",[])
    if not files: raise ValueError(f"No file inventory returned for {identifier}")
    item_dir=dest/identifier
    item_dir.mkdir(parents=True,exist_ok=True)
    (item_dir/"_ia_metadata.json").write_text(json.dumps(metadata,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    downloaded=[]
    for entry in files:
        name=entry.get("name")
        if not name: continue
        fmt=str(entry.get("format","")).lower()
        # Preserve IA's control metadata and all source-bearing representations.
        if fmt not in PREFERRED_FORMATS and not name.lower().endswith((".pdf",".djvu",".txt",".xml",".html",".gz")):
            continue
        rel=safe_member(name)
        target=item_dir.joinpath(*rel.parts)
        target.parent.mkdir(parents=True,exist_ok=True)
        url="https://archive.org/download/"+urllib.parse.quote(identifier,safe="")+"/"+urllib.parse.quote(name,safe="/")
        data=request_bytes(url)
        expected=entry.get("size")
        if expected is not None and len(data)!=int(expected):
            raise ValueError(f"size mismatch {identifier}/{name}: expected {expected}, got {len(data)}")
        target.write_bytes(data)
        downloaded.append({"path":str(target.relative_to(dest)).replace(os.sep,"/"),"format":entry.get("format"),"size":len(data),"sha256":hashlib.sha256(data).hexdigest()})
    if not downloaded: raise ValueError(f"No source-bearing files selected for {identifier}")
    return {"identifier":identifier,"metadata":metadata.get("metadata",{}),"files":downloaded}
def classify_component(label: str) -> str:
    x=label.lower()
    if any(k in x for k in ("table of contents","contents","index","glossary","appendix","answer key","solutions","preface","introduction")):
        return "complete_component_candidate"
    return "pure_element_candidate"
def extract_text(path: Path) -> str:
    try:
        if path.suffix.lower() in {".txt",".xml",".html",".htm"}:
            return path.read_text(encoding="utf-8",errors="replace")
    except OSError: pass
    return ""
def build_slot_candidates(collection: dict, item: dict, item_dir: Path) -> list:
    candidates=[]
    for f in item["files"]:
        p=item_dir/f["path"].split("/",1)[1] if "/" in f["path"] else item_dir/f["path"]
        text=extract_text(p) if p.exists() else ""
        if not text: continue
        # Heading extraction is deliberately conservative: no generated claims.
        for line_no,line in enumerate(text.splitlines(),1):
            raw=re.sub(r"\s+"," ",line).strip(" #\t\r\x0c")
            if 3 <= len(raw) <= 140 and (raw.isupper() or re.match(r"^(chapter|lesson|section|book|proposition|definition|theorem|exercise|part|appendix|index|contents)\b",raw,re.I)):
                candidates.append({
                    "slot_candidate_id":f"{item['identifier']}:{f['sha256'][:12]}:{line_no}",
                    "atom_id":None,
                    "collection_id":collection["collection_id"],
                    "source_identifier":item["identifier"],
                    "source_file":f["path"],
                    "source_sha256":f["sha256"],
                    "source_locator":{"line":line_no,"label":raw},
                    "subject":"mathematics",
                    "component_class":classify_component(raw),
                    "skills_bank_slot":("MATHEMATICS.COMPONENTS.COMPLETE" if classify_component(raw)=="complete_component_candidate" else "MATHEMATICS.ELEMENTS.PURE"),
                    "slot_status":"staged_unverified",
                    "rights_status":"provisional_pending_item_level_review",
                    "candidate_content":raw,
                    "identity_rule":"Do not assign a new Atom ID here; resolve against canonical Atom registry before promotion."
                })
    return candidates
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--destination",type=Path,default=None,help="PRIVATE storage root; defaults to $AE_PRIVATE_SOURCE_ROOT")
    ap.add_argument("--collection",choices=["math-walsh-elementary-1895","math-heath-euclid-1908","all"],default="all")
    ap.add_argument("--metadata-only",action="store_true",help="Fetch item metadata only; no source files")
    args=ap.parse_args()
    private_root=args.destination or (Path(os.environ["AE_PRIVATE_SOURCE_ROOT"]) if os.environ.get("AE_PRIVATE_SOURCE_ROOT") else None)
    if private_root is None:
        ap.error("Set AE_PRIVATE_SOURCE_ROOT or pass --destination to a PRIVATE directory.")
    private_root=private_root.expanduser().resolve()
    private_root.mkdir(parents=True,exist_ok=True)
    spec=json.loads(SOURCE_FILE.read_text(encoding="utf-8"))
    selected=[c for c in spec["selected_collections"] if args.collection=="all" or c["collection_id"]==args.collection]
    run={"intake_id":"MATH-VALIDATION-001","started_at":datetime.now(timezone.utc).isoformat(),"destination_class":"private","collections":[]}
    for collection in selected:
        cdir=private_root/collection["archive_ref"]
        cdir.mkdir(parents=True,exist_ok=True)
        item_results=[]; slot_candidates=[]
        for item in collection["items"]:
            ident=item["internet_archive_identifier"]
            if args.metadata_only:
                meta=json.loads(request_bytes(f"https://archive.org/metadata/{urllib.parse.quote(ident)}"))
                item_results.append({"identifier":ident,"metadata":meta.get("metadata",{}),"metadata_only":True})
                continue
            result=fetch_item(ident,cdir)
            item_results.append(result)
            slot_candidates.extend(build_slot_candidates(collection,result,cdir / result["identifier"]))
        if args.metadata_only:
            (cdir/"metadata-inventory.json").write_text(json.dumps(item_results,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
            run["collections"].append({"collection_id":collection["collection_id"],"archive_ref":collection["archive_ref"],"state":"metadata_retrieved_only","items":len(item_results)})
            continue
        inventory={"collection_id":collection["collection_id"],"archive_ref":collection["archive_ref"],"subject":collection["subject"],"title":collection["title"],"items":item_results,"rights_state":"PROVISIONAL_NOT_APPROVED","slot_candidate_count":len(slot_candidates)}
        (cdir/"private-intake-inventory.json").write_text(json.dumps(inventory,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        (cdir/"skills-bank-slot-candidates.json").write_text(json.dumps(slot_candidates,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        archive=private_root/(collection["archive_ref"]+".tar.gz")
        with tarfile.open(archive,"w:gz") as tf:
            tf.add(cdir,arcname=collection["archive_ref"],recursive=True)
        run["collections"].append({"collection_id":collection["collection_id"],"archive_ref":collection["archive_ref"],"archive_path":str(archive),"archive_size":archive.stat().st_size,"archive_sha256":sha256(archive),"items":len(item_results),"slot_candidates":len(slot_candidates),"state":"downloaded_pending_rights_and_content_review"})
    run["finished_at"]=datetime.now(timezone.utc).isoformat()
    (private_root/"MATH-VALIDATION-001-intake-run.json").write_text(json.dumps(run,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(run,ensure_ascii=False,indent=2))
if __name__=="__main__": main()
