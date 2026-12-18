#!/usr/bin/env python3
"""Acquire exact Heath 1908 Commons PDFs using the documented Commons API.

Downloads original files only after capturing the Commons file page metadata.
The local SHA-256 is authoritative for our archive; Commons SHA-1 is cross-check
metadata only. Source files and inventories must remain in private storage.
"""
from __future__ import annotations
import argparse, hashlib, json, os, tarfile, urllib.parse, urllib.request
from pathlib import Path

API="https://commons.wikimedia.org/w/api.php"
FILES=[
 ("I","File:The thirteen books of Euclid's Elements Volume I.pdf"),
 ("II","File:The thirteen books of Euclid's Elements Volume II.pdf"),
 ("III","File:The thirteen books of Euclid's Elements Volume III.pdf"),
]
ALLOWED=("public domain","public domain mark","cc0","cc zero")

def sha256(path:Path)->str:
 h=hashlib.sha256()
 with path.open("rb") as f:
  for b in iter(lambda:f.read(1024*1024),b""): h.update(b)
 return h.hexdigest()

def api_metadata(title:str)->dict:
 q=urllib.parse.urlencode({"action":"query","format":"json","formatversion":2,
  "titles":title,"prop":"imageinfo","iiprop":"url|size|mime|sha1|extmetadata"})
 req=urllib.request.Request(API+"?"+q,headers={"User-Agent":"AtomicEstate-USAS-001/1.0 (source preservation; contact repository maintainer)"})
 with urllib.request.urlopen(req,timeout=90) as response: data=json.load(response)
 pages=data.get("query",{}).get("pages",[])
 if not pages or pages[0].get("missing"): raise RuntimeError(f"Commons file missing: {title}")
 page=pages[0]; infos=page.get("imageinfo",[])
 if not infos: raise RuntimeError(f"No imageinfo for {title}")
 info=infos[0]; ext=info.get("extmetadata",{})
 license_name=ext.get("LicenseShortName",{}).get("value","")
 usage=ext.get("UsageTerms",{}).get("value","")
 license_url=ext.get("LicenseUrl",{}).get("value","")
 # Strict automated gate: unfamiliar labels must be reviewed, not downloaded as approved.
 normalized=(license_name+" "+usage).lower()
 if not any(x in normalized for x in ALLOWED):
  raise RuntimeError(f"license label not in automatic allowlist for {title}: {license_name!r}; manual rights review required")
 if info.get("mime")!="application/pdf": raise RuntimeError(f"not PDF: {title} ({info.get('mime')})")
 return {"pageid":page.get("pageid"),"title":page.get("title"),"file_url":info["url"],
  "size":info.get("size"),"mime":info.get("mime"),"commons_sha1":info.get("sha1"),
  "license_short_name":license_name,"usage_terms":usage,"license_url":license_url,
  "description_url":ext.get("ImageDescription",{}).get("value",""),
  "artist":ext.get("Artist",{}).get("value",""),"date_time":ext.get("DateTime",{}).get("value","")}

def download(meta:dict,out:Path)->dict:
 req=urllib.request.Request(meta["file_url"],headers={"User-Agent":"AtomicEstate-USAS-001/1.0"})
 h=hashlib.sha256(); h1=hashlib.sha1(); total=0
 with urllib.request.urlopen(req,timeout=120) as response, out.open("wb") as f:
  first=response.read(8)
  if not first.startswith(b"%PDF-"): raise RuntimeError(f"file signature is not PDF: {meta['title']}")
  for chunk in (first,):
   f.write(chunk); h.update(chunk); h1.update(chunk); total+=len(chunk)
  while True:
   chunk=response.read(1024*1024)
   if not chunk: break
   f.write(chunk); h.update(chunk); h1.update(chunk); total+=len(chunk)
 if meta.get("size") and total!=meta["size"]: raise RuntimeError(f"size mismatch for {meta['title']}: {total} != {meta['size']}")
 if meta.get("commons_sha1") and h1.hexdigest()!=meta["commons_sha1"]: raise RuntimeError(f"Commons SHA-1 mismatch for {meta['title']}")
 return {"title":meta["title"],"filename":out.name,"bytes":total,"sha256":h.hexdigest(),"commons_sha1_verified":h1.hexdigest()}

def main():
 p=argparse.ArgumentParser()
 p.add_argument("--destination",type=Path,default=os.environ.get("AE_PRIVATE_SOURCE_ROOT"))
 a=p.parse_args()
 if not a.destination: raise SystemExit("private destination required via --destination or AE_PRIVATE_SOURCE_ROOT")
 root=Path(a.destination).expanduser().resolve()/"math-heath-1908-commons"
 root.mkdir(parents=True,exist_ok=True)
 results=[]
 for volume,title in FILES:
  meta=api_metadata(title)
  (root/f"volume-{volume}-commons-metadata.json").write_text(json.dumps(meta,indent=2)+"\n",encoding="utf-8")
  results.append(download(meta,root/f"volume-{volume}.pdf"))
 archive=root.parent/"math-heath-1908-commons.tar.gz"
 with tarfile.open(archive,"w:gz") as tf:
  for row in results: tf.add(root/row["filename"],arcname=row["filename"])
 with tarfile.open(archive,"r:gz") as tf:
  members=tf.getmembers()
  if len(members)!=3: raise RuntimeError("archive member count mismatch")
  for m in members:
   stream=tf.extractfile(m)
   if stream is None: raise RuntimeError(f"cannot read archive member {m.name}")
   while stream.read(1024*1024): pass
 inventory={"collection_id":"math-heath-1908-commons","status":"downloaded_pending_content_review",
  "files":results,"archive":{"filename":archive.name,"bytes":archive.stat().st_size,"sha256":sha256(archive)}}
 (root/"private-acquisition-inventory.json").write_text(json.dumps(inventory,indent=2)+"\n",encoding="utf-8")
 print(json.dumps({"volume_count":len(results),"archive":inventory["archive"],"status":inventory["status"]},indent=2))
if __name__=="__main__": main()
