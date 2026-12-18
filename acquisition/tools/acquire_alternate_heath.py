#!/usr/bin/env python3
"""Fetch alternate Heath 1908 PDF volumes into private storage.

Only direct file_url records are downloaded. Google Books records remain
catalogue/full-view fallbacks and are never scraped or access-control bypassed.
"""
from __future__ import annotations
import argparse, hashlib, json, os, tarfile, tempfile, urllib.request
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
DEFAULT_MANIFEST=ROOT/"validation-001"/"alternate-source-register.json"

def sha256(path: Path) -> str:
    h=hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda:f.read(1024*1024),b""): h.update(block)
    return h.hexdigest()

def fetch(item: dict, destination: Path, timeout: int=90) -> dict:
    url=item.get("file_url")
    if not url: return {"alternate_id":item["alternate_id"],"status":"not_a_direct_file_source"}
    name=item["alternate_id"]+".pdf"
    target=destination/name
    req=urllib.request.Request(url,headers={"User-Agent":"AtomicEstate-USAS-001/1.0"})
    with urllib.request.urlopen(req,timeout=timeout) as response, target.open("wb") as out:
        content_type=response.headers.get("Content-Type","").lower()
        while True:
            chunk=response.read(1024*1024)
            if not chunk: break
            out.write(chunk)
    with target.open("rb") as f: header=f.read(8)
    if not header.startswith(b"%PDF-"):
        target.unlink(missing_ok=True)
        raise ValueError(f"response is not a PDF: {item['alternate_id']}")
    return {"alternate_id":item["alternate_id"],"url":url,"filename":name,
            "bytes":target.stat().st_size,"sha256":sha256(target),"status":"downloaded_verified_pdf"}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--manifest",type=Path,default=DEFAULT_MANIFEST)
    p.add_argument("--destination",type=Path,default=os.environ.get("AE_PRIVATE_SOURCE_ROOT"))
    p.add_argument("--timeout",type=int,default=90)
    a=p.parse_args()
    if not a.destination: raise SystemExit("private destination required via --destination or AE_PRIVATE_SOURCE_ROOT")
    dest=Path(a.destination).expanduser().resolve()/"alternate-heath-1908"
    dest.mkdir(parents=True,exist_ok=True)
    data=json.loads(a.manifest.read_text(encoding="utf-8"))
    items=[x for x in data["alternate_items"] if x["alternate_id"].startswith("HEATH-1908-") and x.get("file_url")]
    if len(items)!=3: raise SystemExit(f"expected three direct Heath volume URLs, found {len(items)}")
    results=[]
    for item in items: results.append(fetch(item,dest,a.timeout))
    if len(results)!=3 or any(x["status"]!="downloaded_verified_pdf" for x in results):
        raise SystemExit("not all three Heath volumes were downloaded and verified")
    archive=dest.parent/"heath-1908-wilbourhall-alternate.tar.gz"
    with tarfile.open(archive,"w:gz") as tf:
        for row in results: tf.add(dest/row["filename"],arcname=row["filename"])
    # Read every member fully; this checks compressed stream integrity.
    with tarfile.open(archive,"r:gz") as tf:
        members=tf.getmembers()
        if len(members)!=3: raise SystemExit("archive does not contain exactly three PDFs")
        for member in members:
            stream=tf.extractfile(member)
            if stream is None: raise SystemExit("unreadable archive member")
            while stream.read(1024*1024): pass
    inventory={"collection":"heath-1908-wilbourhall-alternate","source_state":"downloaded_pending_page_level_and_rights_review",
      "files":results,"archive":{"filename":archive.name,"bytes":archive.stat().st_size,"sha256":sha256(archive)}}
    (dest/"private-acquisition-inventory.json").write_text(json.dumps(inventory,indent=2)+"\\n",encoding="utf-8")
    print(json.dumps({"downloaded_volumes":len(results),"archive_bytes":archive.stat().st_size,
      "archive_sha256":inventory["archive"]["sha256"],"status":"ACQUIRED_PENDING_REVIEW"},indent=2))
if __name__=="__main__": main()
