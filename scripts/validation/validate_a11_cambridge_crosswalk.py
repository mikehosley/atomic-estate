#!/usr/bin/env python3
"""Deterministically validate A11/T-S1 and Cambridge 0058 coverage map."""
from __future__ import annotations
import json, re, sys
from collections import Counter, defaultdict
from pathlib import Path
import yaml

ROOT=Path(__file__).resolve().parents[2]
A11=ROOT/"canonical/crosswalk/a11-ts1-crosswalk-2026-12-15.json"
MAP=ROOT/"canonical/crosswalk/cambridge-0058-coverage-map-2026-12-16.json"
BASE=ROOT/"canonical/crosswalk/cambridge-0058-framework-base-2026-12-15.json"
SPINE=ROOT/"canonical/spine/wa-load-bearing-spine-skeleton-2026-12-05.json"

def fail(errors, code, **details): errors.append({"error":code,**details})
def frontmatter(path):
    raw=path.read_text(encoding="utf-8")
    m=re.match(r"\A---\s*\n(.*?)\n---\s*(?:\n|\Z)",raw,re.S)
    if not m: raise ValueError("frontmatter_missing")
    x=yaml.safe_load(m.group(1))
    if not isinstance(x,dict): raise ValueError("frontmatter_not_mapping")
    return x

def main():
    errors=[]
    a=json.loads(A11.read_text(encoding="utf-8"))
    m=json.loads(MAP.read_text(encoding="utf-8"))
    b=json.loads(BASE.read_text(encoding="utf-8"))
    s=json.loads(SPINE.read_text(encoding="utf-8"))
    spine={x["code"]:x for x in (s if isinstance(s,list) else s.values()) if isinstance(x,dict) and x.get("code")}
    objectives={x["code"]:x for x in b.get("objectives",[])}
    rows=a.get("spine_rows",[]); atoms=a.get("atom_records",[]); containers=a.get("container_records",[])
    if len(rows)!=273 or len(rows)!=a["metadata"]["counts"]["rows_total"]:
        fail(errors,"spine_row_total_mismatch",actual=len(rows),declared=a["metadata"]["counts"]["rows_total"])
    verdicts=Counter(x.get("verdict") for x in rows)
    if dict(verdicts)!=a["metadata"]["counts"]["rows_by_verdict"]:
        fail(errors,"spine_verdict_count_mismatch",actual=dict(verdicts),declared=a["metadata"]["counts"]["rows_by_verdict"])
    missing_spine=[]; sentence_mismatch=[]; unverified=[]
    for x in rows:
        src=spine.get(x.get("scsa_code"))
        if not src: missing_spine.append(x.get("scsa_code")); continue
        if src.get("sentence")!=x.get("sentence"): sentence_mismatch.append(x.get("scsa_code"))
        if "VERIFIED" not in str(x.get("wa_side_verification","")): unverified.append(x.get("scsa_code"))
    if missing_spine: fail(errors,"crosswalk_spine_codes_missing",codes=missing_spine)
    if sentence_mismatch: fail(errors,"crosswalk_spine_sentence_mismatch",codes=sentence_mismatch)
    if unverified: fail(errors,"crosswalk_spine_rows_not_verified",codes=unverified)

    bad_atom_files=[]; atom_id_mismatch=[]; bad_parents=[]
    spine_codes=set(spine)
    for x in atoms:
        rel=x.get("file"); target=ROOT/str(rel or "")
        if not rel or not target.is_file(): bad_atom_files.append({"id":x.get("atom_id"),"file":rel}); continue
        try: fm=frontmatter(target)
        except Exception as exc:
            bad_atom_files.append({"id":x.get("atom_id"),"file":rel,"detail":str(exc)}); continue
        if str(fm.get("id") or fm.get("atom_id"))!=str(x.get("atom_id")):
            atom_id_mismatch.append({"id":x.get("atom_id"),"file":rel,"frontmatter_id":fm.get("id") or fm.get("atom_id")})
        parent=str(x.get("parent",""))
        if parent not in spine_codes and not re.fullmatch(r"S\.(?:[1-9]|1[0-9]|2[01])",parent) and not parent.startswith("INT-IELTS-"):
            bad_parents.append({"id":x.get("atom_id"),"parent":parent})
    if len(atoms)!=326 or len({x.get("atom_id") for x in atoms})!=len(atoms):
        fail(errors,"atom_record_identity_count_mismatch",total=len(atoms),unique=len({x.get("atom_id") for x in atoms}))
    if bad_atom_files: fail(errors,"atom_file_missing_or_unreadable",records=bad_atom_files)
    if atom_id_mismatch: fail(errors,"atom_file_id_mismatch",records=atom_id_mismatch)
    if bad_parents: fail(errors,"atom_parent_unresolved",records=bad_parents)

    bad_containers=[x.get("file") for x in containers if not x.get("file") or not (ROOT/str(x.get("file"))).is_file()]
    if len(containers)!=256 or len(containers)!=a["metadata"]["counts"]["container_files_total"]:
        fail(errors,"container_record_total_mismatch",actual=len(containers),declared=a["metadata"]["counts"]["container_files_total"])
    if bad_containers: fail(errors,"container_file_missing",files=bad_containers)
    bad_container_codes=[x for x in containers if not (
        x.get("code") in spine_codes or
        str(x.get("code","")).startswith("INT-IELTS-") or
        (x.get("code") is None and x.get("carry_state")=="STANDARD_NEUTRAL" and
         "IELTS intake parent" in str(x.get("note",""))))]
    if bad_container_codes: fail(errors,"container_code_unresolved",records=bad_container_codes)

    code_refs=[]
    for x in rows:
        code_refs += [v.get("code") for v in x.get("cambridge_objectives",[]) if isinstance(v,dict)]
    for x in atoms: code_refs += list(x.get("cambridge_objectives",[]))
    for x in containers: code_refs += list(x.get("cambridge_objectives",[]))
    missing_codes=sorted({str(x) for x in code_refs if x not in objectives})
    if missing_codes: fail(errors,"crosswalk_objective_codes_missing_from_framework_base",codes=missing_codes)

    coverage_distinct=len({v.get("code") for x in rows for v in x.get("cambridge_objectives",[]) if isinstance(v,dict) and v.get("role")=="coverage"})
    declared=a["metadata"]["counts"].get("distinct_cambridge_objectives_cited_as_coverage")
    if coverage_distinct!=declared: fail(errors,"distinct_coverage_objective_count_mismatch",actual=coverage_distinct,declared=declared)
    if len(objectives)!=581 or len(objectives)!=len(b.get("objectives",[])):
        fail(errors,"framework_objective_total_mismatch",actual=len(objectives),expected=581)

    actual_classes=Counter(); actual_stages=defaultdict(Counter); class_mismatches=[]
    for x in m.get("objectives",[]):
        e=x.get("evidence",{})
        if e.get("canonical_records"): derived="covered-verified"
        elif e.get("supplemental_records"): derived="carried-supplemental"
        elif e.get("crosswalk_rows"): derived="covered-partial"
        else: derived="not covered"
        actual_classes[derived]+=1; actual_stages[str(x.get("stage"))][derived]+=1
        if derived!=x.get("coverage_class"):
            class_mismatches.append({"code":x.get("code"),"declared":x.get("coverage_class"),"derived":derived})
        if x.get("code") not in objectives: fail(errors,"coverage_map_objective_not_in_base",code=x.get("code"))
    declared_classes=m["metadata"]["counts"]
    if dict(actual_classes)!=declared_classes: fail(errors,"coverage_map_class_totals_mismatch",actual=dict(actual_classes),declared=declared_classes)
    if class_mismatches: fail(errors,"coverage_map_evidence_class_mismatch",records=class_mismatches)
    canonical_files=sorted((ROOT/"canonical/atoms/cambridge_k6").rglob("*.json"))
    canonical_ids=set()
    for pth in canonical_files:
        try:
            record=json.loads(pth.read_text(encoding="utf-8"))
            if record.get("atom_id"): canonical_ids.add(str(record["atom_id"]))
        except Exception as exc:
            fail(errors,"canonical_atom_file_parse_error",path=pth.relative_to(ROOT).as_posix(),detail=str(exc))
    missing_evidence_ids=set()
    for objective in m.get("objectives",[]):
        evidence=objective.get("evidence",{})
        for field in ("canonical_records","supplemental_records"):
            for ref in evidence.get(field,[]):
                if str(ref) not in canonical_ids: missing_evidence_ids.add(str(ref))
    if missing_evidence_ids: fail(errors,"coverage_map_atom_evidence_unresolved",atom_ids=sorted(missing_evidence_ids))
    declared_stages=m["metadata"].get("per_stage",{})
    normalized={k:dict(v) for k,v in actual_stages.items()}
    if normalized!=declared_stages: fail(errors,"coverage_map_stage_totals_mismatch",actual=normalized,declared=declared_stages)

    result={"status":"PASS" if not errors else "FAIL","errors":errors,"counts":{
        "spine_rows":len(rows),"spine_codes_resolved":len(rows)-len(missing_spine),
        "spine_sentences_exact":len(rows)-len(sentence_mismatch),"spine_rows_verified":len(rows)-len(unverified),
        "atom_records":len(atoms),"atom_files_resolved":len(atoms)-len(bad_atom_files),
        "atom_ids_matched_to_frontmatter":len(atoms)-len(atom_id_mismatch),
        "atom_parents_resolved":len(atoms)-len(bad_parents),
        "container_records":len(containers),"container_files_resolved":len(containers)-len(bad_containers),
        "framework_objectives":len(objectives),"crosswalk_objective_refs":len(code_refs),
        "coverage_map_objectives":len(m.get("objectives",[])),"coverage_map_evidence_class_mismatches":len(class_mismatches),
        "canonical_atom_files":len(canonical_files),"canonical_atom_ids":len(canonical_ids),
        "coverage_map_evidence_atom_ids_resolved":sum(len(x.get("evidence",{}).get("canonical_records",[]))+len(x.get("evidence",{}).get("supplemental_records",[])) for x in m.get("objectives",[]))-len(missing_evidence_ids),
        "distinct_spine_coverage_objectives":coverage_distinct}}
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return 1 if errors else 0

if __name__=="__main__": sys.exit(main())
