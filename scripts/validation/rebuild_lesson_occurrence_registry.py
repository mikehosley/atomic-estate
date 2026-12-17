#!/usr/bin/env python3
"""Validate and index senior lesson occurrences separately from canonical Atoms."""
import json,re,sys
from collections import Counter,defaultdict
from pathlib import Path
import yaml
ROOT=Path(__file__).resolve().parents[2]
OCC_ROOT=ROOT/"canonical/scsa_g10_12"
ATOM_ROOT=ROOT/"atoms"
STRUCTURED=ROOT/"canonical/atoms/cambridge_k6"
WA_SPINE=ROOT/"canonical/spine/wa-load-bearing-spine-skeleton-2026-12-05.json"
def fm(raw):
 m=re.match(r"\A---\s*\n(.*?)\n---\s*(?:\n|\Z)",raw,re.S)
 if not m: raise ValueError("frontmatter_missing")
 obj=yaml.safe_load(m.group(1))
 if not isinstance(obj,dict): raise ValueError("frontmatter_not_mapping")
 return obj
def main():
 atom_ids=set();standard_codes=set();errors=[];source_scan=Counter()
 for p in ATOM_ROOT.rglob("*.md"):
  try:
   x=fm(p.read_text(encoding="utf-8"));aid=x.get("id") or x.get("atom_id")
   if not aid: raise ValueError("missing_atom_id")
   atom_ids.add(str(aid));source_scan["markdown_files_validated"]+=1
  except Exception as e:
   errors.append({"path":p.relative_to(ROOT).as_posix(),"error":"source_atom_scan_failed","detail":str(e)})
 for p in STRUCTURED.rglob("*.json"):
  try:
   x=json.loads(p.read_text(encoding="utf-8"))
   if not isinstance(x,dict): raise ValueError("structured_atom_not_object")
   if not x.get("atom_id"): raise ValueError("missing_atom_id")
   atom_ids.add(str(x["atom_id"]));source_scan["structured_files_validated"]+=1
  except Exception as e:
   errors.append({"path":p.relative_to(ROOT).as_posix(),"error":"structured_atom_scan_failed","detail":str(e)})
 try:
  spine=json.loads(WA_SPINE.read_text(encoding="utf-8"))
  if not isinstance(spine,list): raise ValueError("wa_spine_not_array")
  for row in spine:
   if not isinstance(row,dict) or not row.get("code"): raise ValueError("wa_spine_row_missing_code")
   standard_codes.add(str(row["code"]))
  source_scan["wa_standard_codes_validated"]=len(standard_codes)
 except Exception as e:
  errors.append({"path":WA_SPINE.relative_to(ROOT).as_posix(),"error":"standard_code_registry_scan_failed","detail":str(e)})
 records=[];seen=defaultdict(list);by_grade=Counter();by_kind=Counter();by_disposition=Counter();counts=Counter()
 files=sorted(p for p in OCC_ROOT.rglob("*.md") if "/records/" in p.as_posix())
 for p in files:
  rel=p.relative_to(ROOT).as_posix()
  try:
   x=fm(p.read_text(encoding="utf-8"))
   occ=str(x.get("occ_id") or x.get("id") or "")
   if not occ: raise ValueError("missing_occurrence_id")
   grade=str(x.get("grade") or "")
   occurrence_key=f"{grade}:{occ}"
   anchor=str(x.get("anchor_id") or "")
   anchor_type=str(x.get("anchor_type") or "atom")
   if not anchor: errors.append({"path":rel,"error":"missing_anchor_reference"})
   elif anchor=="NOT-YET-SUPPORTED": counts["anchor_not_yet_supported"]+=1
   elif anchor_type=="code" and anchor in standard_codes: counts["standard_code_resolved"]+=1
   elif anchor_type=="code": errors.append({"path":rel,"error":"standard_code_reference_unresolved","anchor_id":anchor})
   elif anchor in atom_ids: counts["anchor_atom_resolved"]+=1
   else: errors.append({"path":rel,"error":"anchor_atom_reference_unresolved","anchor_id":anchor})
   if x.get("id") and str(x["id"])!=occ: errors.append({"path":rel,"error":"id_occ_id_disagreement","id":x["id"],"occ_id":occ})
   seen[occurrence_key].append(rel)
   row={"occurrence_key":occurrence_key,"occurrence_id":occ,"record_profile":"senior_lesson_occurrence","source_path":rel,
        "grade":grade,"lesson":x.get("lesson"),"semester":x.get("semester"),
        "kind":x.get("kind") or x.get("type"),"disposition":x.get("disposition"),
        "anchor_type":anchor_type,
        "anchor_atom_id":anchor if anchor_type!="code" and anchor in atom_ids else None,
        "anchor_standard_code":anchor if anchor_type=="code" and anchor in standard_codes else None,
        "anchor_resolution":("STANDARD_CODE_RESOLVED" if anchor_type=="code" and anchor in standard_codes else "ATOM_RESOLVED" if anchor_type!="code" and anchor in atom_ids else "OPEN_EXCEPTION"),
        "source_file":x.get("source_file"),"source_catalogue":x.get("catalogue_source")}
   records.append(row);by_grade[grade]+=1;by_kind[str(row["kind"])]+=1;by_disposition[str(x.get("disposition"))]+=1
  except Exception as e: errors.append({"path":rel,"error":str(e)})
 duplicates={k:v for k,v in seen.items() if len(v)>1}
 for k,v in duplicates.items(): errors.append({"occurrence_id":k,"error":"duplicate_occurrence_id","paths":v})
 if len(files)!=len(records): errors.append({"error":"unparsed_occurrence_file_count","files":len(files),"records":len(records)})
 output={"registry":"Atomic Estate — Senior Lesson Occurrence Registry","assembled":"2026-12-17",
  "identity_rule":"Occurrence keys are grade-scoped lesson-instance identifiers, not canonical knowledge Atom IDs. Anchor references are typed: Atom anchors resolve against the Atom registry; curriculum-code anchors resolve against the WA standard spine; explicit NOT-YET-SUPPORTED anchors remain open exceptions and are never promoted into Atom identities.",
  "record_count":len(records),"unique_occurrence_keys":len(seen),"source_scan_counts":dict(source_scan),"anchor_resolution_counts":dict(counts),"counts_by_grade":dict(sorted(by_grade.items())),
  "counts_by_kind":dict(sorted(by_kind.items())),"counts_by_disposition":dict(sorted(by_disposition.items())),
  "errors":errors,"records":sorted(records,key=lambda x:(str(x["grade"]),str(x["lesson"]),x["occurrence_id"]))}
 if errors:
  print(json.dumps({"status":"FAIL","record_count":len(records),"unique_occurrence_keys":len(seen),"source_scan_counts":dict(source_scan),"error_count":len(errors),"errors":errors[:100]},indent=2));return 1
 dest=ROOT/"index/senior-lesson-occurrence-registry-2026-12-17.json";dest.parent.mkdir(parents=True,exist_ok=True)
 dest.write_text(json.dumps(output,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
 print(json.dumps({"status":"PASS_WITH_EXPLICIT_HOLDS" if counts["anchor_not_yet_supported"] else "PASS","record_count":len(records),"unique_occurrence_keys":len(seen),
  "source_scan_counts":dict(source_scan),"anchor_resolution_counts":dict(counts),"counts_by_grade":output["counts_by_grade"],"counts_by_kind":output["counts_by_kind"],
  "counts_by_disposition":output["counts_by_disposition"],"output":dest.relative_to(ROOT).as_posix()},indent=2))
 return 0
if __name__=="__main__":sys.exit(main())
