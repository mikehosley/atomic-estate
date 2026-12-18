#!/usr/bin/env python3
"""Reconcile private USAS slot candidates to existing canonical Atom IDs.

Input/output are private intake files. This tool never mints Atom IDs and never
promotes a candidate. Exact/probable matches are review queues only; rights and
content validation remain independent human gates.
"""
from __future__ import annotations
import argparse, json, re, unicodedata
from pathlib import Path

def norm(value: str) -> str:
    value = unicodedata.normalize("NFKC", value or "").casefold()
    return re.sub(r"[^a-z0-9]+", " ", value).strip()

def load_registry(path: Path):
    data=json.loads(path.read_text(encoding="utf-8"))
    records=[]
    for row in data.get("records", []):
        atom_id=row.get("atom_id")
        terms=[]
        for key in ("target_lexical_unit","family","linguistic_container_type"):
            if row.get(key): terms.append(str(row[key]))
        # Keep source path as provenance, never as a semantic match.
        if atom_id: records.append({"atom_id":atom_id,"source_path":row.get("source_path"),"terms":terms})
    return records

def reconcile(candidate: dict, records: list[dict]) -> dict:
    label=str(candidate.get("candidate_content") or candidate.get("source_locator",{}).get("label") or "")
    n=norm(label)
    exact=[r for r in records if any(norm(t)==n and n for t in r["terms"])]
    if len(exact)==1:
        status="exact_match"
        matches=exact
    elif len(exact)>1:
        status="duplicate_match"
        matches=exact
    else:
        tokens=set(n.split())
        scored=[]
        for r in records:
            best=0.0
            for term in r["terms"]:
                t=norm(term)
                if not t: continue
                tt=set(t.split())
                score=len(tokens & tt)/max(1,len(tokens | tt))
                best=max(best,score)
            if best>=0.5: scored.append((best,r))
        scored.sort(key=lambda x:(-x[0],x[1]["atom_id"]))
        matches=[{"atom_id":r["atom_id"],"source_path":r["source_path"],"score":round(score,4)} for score,r in scored[:5]]
        status="probable_match" if matches else "no_match"
    return {
        "slot_candidate_id":candidate.get("slot_candidate_id"),
        "collection_id":candidate.get("collection_id"),
        "source_identifier":candidate.get("source_identifier"),
        "source_file":candidate.get("source_file"),
        "source_sha256":candidate.get("source_sha256"),
        "source_locator":candidate.get("source_locator"),
        "skills_bank_slot":candidate.get("skills_bank_slot"),
        "candidate_content":label,
        "reconciliation_status":status,
        "canonical_atom_matches":matches,
        "assigned_atom_id":matches[0]["atom_id"] if status=="exact_match" else None,
        "rights_status":candidate.get("rights_status","unknown"),
        "promotion_status":"blocked_pending_rights_and_content_review",
        "identity_rule":"Only an exact, reviewed match may reference an existing Atom ID. Never mint a new ID from this queue."
    }

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--candidates",type=Path,required=True)
    p.add_argument("--registry",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    candidates=json.loads(a.candidates.read_text(encoding="utf-8"))
    if not isinstance(candidates,list): raise SystemExit("candidate input must be a JSON array")
    records=load_registry(a.registry)
    rows=[reconcile(c,records) for c in candidates]
    summary={"schema":"USAS-001-MATH-SLOT-RECONCILIATION-1.0","candidate_count":len(rows),
      "exact_match":sum(x["reconciliation_status"]=="exact_match" for x in rows),
      "probable_match":sum(x["reconciliation_status"]=="probable_match" for x in rows),
      "duplicate_match":sum(x["reconciliation_status"]=="duplicate_match" for x in rows),
      "no_match":sum(x["reconciliation_status"]=="no_match" for x in rows),
      "promoted":0,"rights_gate":"HUMAN_REVIEW_REQUIRED","new_atom_ids_minted":0}
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps({"summary":summary,"candidates":rows},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(summary,indent=2))
if __name__=="__main__": main()
