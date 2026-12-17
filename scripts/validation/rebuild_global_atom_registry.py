#!/usr/bin/env python3
"""Build one deterministic registry over canonical Atoms and their representations."""
import json,re,sys
from collections import defaultdict
from pathlib import Path
import yaml
ROOT=Path(__file__).resolve().parents[2]
MARKDOWN=ROOT/"atoms"
STRUCTURED=ROOT/"canonical/atoms/cambridge_k6"
MIRRORS=ROOT/"canonical/scsa_y1_9"
def fm(raw):
 m=re.match(r"\A---\s*\n(.*?)\n---\s*(?:\n|\Z)",raw,re.S)
 if not m: raise ValueError("frontmatter_missing")
 x=yaml.safe_load(m.group(1))
 if not isinstance(x,dict): raise ValueError("frontmatter_not_mapping")
 return x
def main():
 records=[];errors=[];seen=defaultdict(list);source_rows={}
 for p in sorted(MARKDOWN.rglob("*.md")):
  rel=p.relative_to(ROOT).as_posix()
  try:
   meta=fm(p.read_text(encoding="utf-8"));aid=str(meta.get("id") or meta.get("atom_id") or "")
   if not aid: raise ValueError("missing_atom_id")
   row={"atom_id":aid,"record_profile":"source_native_markdown","source_path":rel,"mirror_paths":[],
        "alternate_record_paths":[],"identity_state":"CANONICAL",
        "level":meta.get("level"),"family":meta.get("family"),"mode":meta.get("mode"),
        "mode_basis":meta.get("mode_basis"),"separation":meta.get("separation"),
        "catalogue_source":meta.get("catalogue_source")}
   seen[aid].append(rel);records.append(row);source_rows[aid]=row
  except Exception as e: errors.append({"path":rel,"error":str(e)})
 y10_root=MIRRORS/"y10"
 y10_paths=sorted(p for p in y10_root.rglob("*.md")
  if "records" in p.relative_to(y10_root).parts and "superseded" not in p.relative_to(y10_root).parts)
 y10_ids=defaultdict(list);identity_conflicts=[]
 for p in y10_paths:
  rel=p.relative_to(ROOT).as_posix()
  try:
   meta=fm(p.read_text(encoding="utf-8"));aid=str(meta.get("id") or meta.get("atom_id") or "")
   if not aid: raise ValueError("missing_atom_id")
   y10_ids[aid].append(rel)
   if aid in source_rows:
    row=source_rows[aid]
    row["alternate_record_paths"].append(rel)
    row["identity_state"]="CONFLICT_PENDING_SUPERSESSION_GOVERNANCE"
    identity_conflicts.append({"atom_id":aid,"existing_source_path":row["source_path"],
      "year10_rebuild_path":rel,"rebuild_note":meta.get("rebuild"),
      "disposition":"Both records preserved. The Year 10 rebuild says it replaces a JOB 1 record, but the estate has not yet recorded a governed supersession decision for this exact pair."})
   else:
    row={"atom_id":aid,"record_profile":"canonical_scsa_y10_markdown","source_path":rel,
      "mirror_paths":[],"alternate_record_paths":[],"identity_state":"CANONICAL",
      "level":meta.get("level"),"family":meta.get("family"),"mode":meta.get("mode"),
      "mode_basis":meta.get("mode_basis"),"separation":meta.get("separation")}
    seen[aid].append(rel);records.append(row)
  except Exception as e: errors.append({"path":rel,"error":str(e)})
 for aid,paths in y10_ids.items():
  if len(paths)>1: errors.append({"atom_id":aid,"error":"duplicate_active_y10_id","paths":paths})
 mirror_paths=sorted(p for p in MIRRORS.rglob("*.md")
  if p.relative_to(MIRRORS).parts
  and p.relative_to(MIRRORS).parts[0] in {f"y{i}" for i in range(1,10)}
  and "records" in p.relative_to(MIRRORS).parts
  and "superseded" not in p.relative_to(MIRRORS).parts)
 mirror_ids=defaultdict(list);mirror_links_verified=0
 for p in mirror_paths:
  rel=p.relative_to(ROOT).as_posix()
  try:
   meta=fm(p.read_text(encoding="utf-8"));aid=str(meta.get("id") or meta.get("atom_id") or "")
   mirror_ids[aid].append(rel)
   if aid not in source_rows:
    errors.append({"path":rel,"error":"mirror_atom_id_not_in_source_registry","atom_id":aid});continue
   source_ref=meta.get("source_atom");expected=source_rows[aid]["source_path"]
   if source_ref!=expected:
    errors.append({"path":rel,"error":"mirror_source_atom_pointer_mismatch","atom_id":aid,"expected":expected,"actual":source_ref});continue
   if not source_ref or not (ROOT/str(source_ref)).is_file():
    errors.append({"path":rel,"error":"mirror_source_atom_file_missing","source_atom":source_ref});continue
   source_meta=fm((ROOT/str(source_ref)).read_text(encoding="utf-8"))
   if str(source_meta.get("id") or source_meta.get("atom_id") or "")!=aid:
    errors.append({"path":rel,"error":"mirror_source_atom_id_mismatch","atom_id":aid,"source_atom":source_ref});continue
   source_rows[aid]["mirror_paths"].append(rel);mirror_links_verified+=1
  except Exception as e: errors.append({"path":rel,"error":str(e)})
 for aid,paths in mirror_ids.items():
  if len(paths)>1: errors.append({"atom_id":aid,"error":"duplicate_mirror_id","paths":paths})
 for p in sorted(STRUCTURED.rglob("*.json")):
  rel=p.relative_to(ROOT).as_posix()
  try:
   obj=json.loads(p.read_text(encoding="utf-8"));aid=str(obj.get("atom_id") or "")
   if not aid: raise ValueError("missing_atom_id")
   h=obj.get("packet_header",{})
   row={"atom_id":aid,"record_profile":"structured_lexical_json","source_path":rel,
        "family":p.parent.name,"linguistic_container_type":obj.get("linguistic_container_type"),
        "target_lexical_unit":obj.get("target_lexical_unit"),
        "packet_format":h.get("format") if isinstance(h,dict) else None,
        "substance_sha256":h.get("verification",{}).get("substance_sha256") if isinstance(h,dict) else None}
   seen[aid].append(rel);records.append(row)
  except Exception as e: errors.append({"path":rel,"error":str(e)})
 duplicates={k:v for k,v in seen.items() if len(v)>1}
 for aid,paths in duplicates.items(): errors.append({"atom_id":aid,"error":"global_atom_id_collision","paths":paths})
 if errors:
  print(json.dumps({"status":"FAIL","record_count":len(records),"unique_ids":len(seen),"mirror_links_verified":mirror_links_verified,"error_count":len(errors),"errors":errors[:100]},indent=2));return 1
 output={"registry":"Atomic Estate — Global Canonical Atom Address Registry","assembled":"2026-12-17",
  "identity_rule":"One canonical Atom ID per knowledge unit. Source-native and structured profiles are canonical records; Y1–9 files are verified mirrors; Y10 records without an earlier source record are canonical records; unresolved same-ID Y10 rebuild pairs are represented as one identity with a conflict hold. Lesson occurrences have a separate registry.",
  "record_count":len(records),"unique_atom_ids":len(seen),
  "physical_record_counts":{"source_native_markdown":sum(1 for x in records if x["record_profile"]=="source_native_markdown"),"canonical_scsa_y10_markdown":len(y10_paths),"canonical_scsa_y1_y9_mirror_markdown":len(mirror_paths),"structured_lexical_json":sum(1 for x in records if x["record_profile"]=="structured_lexical_json")},
  "mirror_links_verified":mirror_links_verified,"identity_conflict_count":len(identity_conflicts),
  "identity_conflicts":identity_conflicts,
  "counts_by_profile":{k:sum(1 for x in records if x["record_profile"]==k) for k in ("source_native_markdown","canonical_scsa_y10_markdown","structured_lexical_json")},
  "errors":errors,"records":sorted(records,key=lambda x:x["atom_id"])}
 dest=ROOT/"index/atom-address-registry-2026-12-17.json";dest.parent.mkdir(parents=True,exist_ok=True)
 dest.write_text(json.dumps(output,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
 print(json.dumps({"status":"PASS_WITH_HOLDS" if identity_conflicts else "PASS","record_count":len(records),"unique_atom_ids":len(seen),
  "counts_by_profile":output["counts_by_profile"],"physical_record_counts":output["physical_record_counts"],
  "mirror_links_verified":mirror_links_verified,"identity_conflict_count":len(identity_conflicts),
  "output":dest.relative_to(ROOT).as_posix()},indent=2))
 return 0
if __name__=="__main__":sys.exit(main())
