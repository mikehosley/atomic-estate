#!/usr/bin/env python3
"""Build one deterministic registry over every canonical Atom profile."""
import hashlib,json,re,sys
from collections import defaultdict
from pathlib import Path
import yaml
ROOT=Path(__file__).resolve().parents[2]
MARKDOWN=ROOT/"atoms"
STRUCTURED=ROOT/"canonical/atoms/cambridge_k6"
def fm(raw):
 m=re.match(r"\A---\s*\n(.*?)\n---\s*(?:\n|\Z)",raw,re.S)
 if not m: raise ValueError("frontmatter_missing")
 x=yaml.safe_load(m.group(1))
 if not isinstance(x,dict): raise ValueError("frontmatter_not_mapping")
 return x
def main():
 records=[];errors=[];seen=defaultdict(list)
 for p in sorted(MARKDOWN.rglob("*.md")):
  rel=p.relative_to(ROOT).as_posix()
  try:
   meta=fm(p.read_text(encoding="utf-8"));aid=meta.get("id") or meta.get("atom_id")
   if not aid: raise ValueError("missing_atom_id")
   row={"atom_id":str(aid),"record_profile":"source_native_markdown","source_path":rel,
        "level":meta.get("level"),"family":meta.get("family"),"mode":meta.get("mode"),
        "mode_basis":meta.get("mode_basis"),"separation":meta.get("separation"),
        "catalogue_source":meta.get("catalogue_source")}
   seen[str(aid)].append(rel);records.append(row)
  except Exception as e: errors.append({"path":rel,"error":str(e)})
 for p in sorted(STRUCTURED.rglob("*.json")):
  rel=p.relative_to(ROOT).as_posix()
  try:
   obj=json.loads(p.read_text(encoding="utf-8"));aid=obj.get("atom_id")
   if not aid: raise ValueError("missing_atom_id")
   h=obj.get("packet_header",{})
   row={"atom_id":str(aid),"record_profile":"structured_lexical_json","source_path":rel,
        "family":p.parent.name,"linguistic_container_type":obj.get("linguistic_container_type"),"target_lexical_unit":obj.get("target_lexical_unit"),
        "packet_format":h.get("format") if isinstance(h,dict) else None,
        "substance_sha256":h.get("verification",{}).get("substance_sha256") if isinstance(h,dict) else None}
   seen[str(aid)].append(rel);records.append(row)
  except Exception as e: errors.append({"path":rel,"error":str(e)})
 duplicates={k:v for k,v in seen.items() if len(v)>1}
 for aid,paths in duplicates.items(): errors.append({"atom_id":aid,"error":"global_atom_id_collision","paths":paths})
 output={"registry":"Atomic Estate — Global Canonical Atom Address Registry","assembled":"2026-12-17",
  "identity_rule":"One canonical Atom ID per knowledge unit across source-native and structured record profiles. Serialization profile is metadata, not a second identity.",
  "record_count":len(records),"unique_atom_ids":len(seen),
  "physical_record_counts":{"source_native_markdown":sum(1 for x in records if x["record_profile"]=="source_native_markdown"),"canonical_scsa_y1_y9_mirror_markdown":len(mirror_paths),"structured_lexical_json":sum(1 for x in records if x["record_profile"]=="structured_lexical_json")},
  "counts_by_profile":{k:sum(1 for x in records if x["record_profile"]==k) for k in ("source_native_markdown","structured_lexical_json")},
  "errors":errors,"records":sorted(records,key=lambda x:x["atom_id"])}
 if errors:
  print(json.dumps({"status":"FAIL","record_count":len(records),"unique_ids":len(seen),"errors":errors[:100]},indent=2));return 1
 dest=ROOT/"index/atom-address-registry-2026-12-17.json";dest.parent.mkdir(parents=True,exist_ok=True)
 dest.write_text(json.dumps(output,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
 print(json.dumps({"status":"PASS","record_count":len(records),"unique_atom_ids":len(seen),
  "counts_by_profile":output["counts_by_profile"],"physical_record_counts":output["physical_record_counts"],"mirror_links_verified":sum(len(x.get("mirror_paths",[])) for x in records),"output":dest.relative_to(ROOT).as_posix()},indent=2))
 return 0
if __name__=="__main__":sys.exit(main())
