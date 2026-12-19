#!/usr/bin/env python3
"""Rank acquisition targets without allowing quality scores to override rights gates."""
from __future__ import annotations
import argparse, json, pathlib, sys
import yaml
ROOT = pathlib.Path(__file__).resolve().parents[1]
POLICY = ROOT / "selection" / "selection-policy.yaml"
FEATURES = ("rights_clarity_and_redistribution","completeness_and_collection_integrity","authority_and_edition_quality","toc_index_and_searchability","scholarly_or_editorial_annotations","ocr_and_machine_readability","provenance_and_catalogue_quality","preservation_quality")
def evaluate(candidate: dict, policy: dict) -> dict:
    gate=policy["rights_gate"]; rights=candidate.get("rights",{}); status=rights.get("status","unknown")
    evidence_ok=bool(rights.get("evidence_uri")) and bool(rights.get("jurisdiction")) and bool(rights.get("exact_edition_verified"))
    if status in gate["quarantine_statuses"] or status not in gate["approved_statuses"]+gate["metadata_only_statuses"]:
        eligibility,disposition="blocked","quarantine"
    elif status=="restricted_reference": eligibility,disposition="metadata_only","metadata_only"
    elif gate["require_evidence"] and not evidence_ok: eligibility,disposition="blocked","quarantine"
    else: eligibility,disposition="eligible","rights_review_complete_pending_human_release"
    scores=candidate.get("scores",{})
    invalid={k:v for k,v in scores.items() if k in FEATURES and (not isinstance(v,(int,float)) or v<0 or v>5)}
    if invalid: raise ValueError(f"candidate {candidate.get('candidate_id','?')}: scores must be numeric 0..5: {invalid}")
    weights=policy["weights"]; total_weight=sum(weights.values())
    weighted=round(sum((float(scores.get(k,0))/5)*w for k,w in weights.items()),2)
    target=candidate.get("target_type","individual_atom")
    preference=policy.get("target_types",{}).get(target,{}).get("preference",0)
    return {"candidate_id":candidate.get("candidate_id"),"work_id":candidate.get("work_id"),"target_type":target,"rights_status":status,"eligibility":eligibility,"disposition":disposition,"rights_evidence_complete":evidence_ok,"weighted_quality_score":round(weighted/total_weight*100,2),"target_preference":preference,"total_score":round(weighted/total_weight*100+preference/100,2) if eligibility=="eligible" else 0,"scores":{k:scores.get(k,0) for k in FEATURES},"selection_rationale":candidate.get("selection_rationale",""),"alternatives_considered":candidate.get("alternatives_considered",[])}
def rank(payload: dict, policy: dict) -> dict:
    candidates=payload.get("candidates")
    if not isinstance(candidates,list) or not candidates: raise ValueError("input must contain a non-empty candidates array")
    evaluated=[evaluate(c,policy) for c in candidates]
    evaluated.sort(key=lambda x:(x["eligibility"]=="eligible",x["total_score"],x["target_preference"]),reverse=True)
    eligible=[x for x in evaluated if x["eligibility"]=="eligible"]
    return {"policy_version":policy["policy_version"],"selection_status":"eligible_candidates_ranked" if eligible else "no_redistributable_candidate","selected_candidate_id":eligible[0]["candidate_id"] if eligible else None,"ranked_candidates":evaluated,"human_review_required":True,"limitations":["Scores rank research candidates; they do not grant copyright permission.","A human reviewer must inspect edition/title pages, rights evidence, jurisdiction, and package contents.","Restricted-reference candidates remain metadata-only; unknown/conflicting rights are quarantined."]}
def main() -> int:
    parser=argparse.ArgumentParser(); parser.add_argument("input",type=pathlib.Path); parser.add_argument("--output",type=pathlib.Path); args=parser.parse_args()
    try:
        policy=yaml.safe_load(POLICY.read_text(encoding="utf-8")); payload=json.loads(args.input.read_text(encoding="utf-8")); result=rank(payload,policy)
    except (OSError,ValueError,json.JSONDecodeError,yaml.YAMLError) as exc:
        print(f"SOURCE SELECTION ERROR: {exc}",file=sys.stderr); return 2
    rendered=json.dumps(result,ensure_ascii=False,indent=2)+"\n"
    if args.output: args.output.write_text(rendered,encoding="utf-8")
    print(rendered,end=""); return 0
if __name__=="__main__": raise SystemExit(main())
