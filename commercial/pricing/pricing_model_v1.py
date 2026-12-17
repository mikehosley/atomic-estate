#!/usr/bin/env python3
"""Transparent parameter-driven wholesale pricing model; all defaults illustrative."""
import json, sys
from pathlib import Path

def money(x): return round(x + 1e-9, 2)

def calculate(p):
    u = p["units"]
    n, learners = int(u["atoms_selected"]), int(u["learners_in_cohort"])
    if n < 1 or learners < 1: raise ValueError("atom count and cohort size must be positive")
    atom_cost = n * float(u["atom_replacement_cost_usd"])
    atom_charge = atom_cost * float(u["atom_pricing_multiplier"])
    synthesis_cost = float(u["synthesis_hours"]) * float(u["synthesis_loaded_hourly_cost_usd"])
    synthesis_charge = synthesis_cost * float(u["synthesis_pricing_multiplier"])
    teacher_hours = sum(float(u[k]) for k in ("teacher_delivery_hours", "teacher_preparation_hours", "teacher_assessment_feedback_hours"))
    teacher_pay = teacher_hours * float(u["teacher_loaded_hourly_compensation_usd"])
    component_sum = atom_charge + synthesis_charge + teacher_pay
    overhead = component_sum * float(u["overhead_rate"])
    wholesale = component_sum + overhead
    margin = float(u["reseller_margin_rate"])
    if not 0 <= margin < 1: raise ValueError("reseller margin must be >= 0 and < 1")
    resale = wholesale / (1 - margin) if margin else wholesale
    return {
      "scenario": p.get("scenario_name"), "status": p.get("status"), "currency": p.get("currency", "USD"),
      "eligible_atoms": n,
      "atoms": {"allocated_cost": money(atom_cost), "multiplier": float(u["atom_pricing_multiplier"]), "priced_component": money(atom_charge)},
      "synthesis": {"hours": money(float(u["synthesis_hours"])), "loaded_rate": money(float(u["synthesis_loaded_hourly_cost_usd"])), "cost": money(synthesis_cost), "multiplier": float(u["synthesis_pricing_multiplier"]), "priced_component": money(synthesis_charge)},
      "teacher": {"delivery_hours": money(float(u["teacher_delivery_hours"])), "preparation_hours": money(float(u["teacher_preparation_hours"])), "assessment_feedback_hours": money(float(u["teacher_assessment_feedback_hours"])), "paid_hours": money(teacher_hours), "loaded_rate": money(float(u["teacher_loaded_hourly_compensation_usd"])), "ring_fenced_pay": money(teacher_pay)},
      "overhead": {"rate": float(u["overhead_rate"]), "amount": money(overhead)},
      "producer_wholesale_price": money(wholesale), "cohort_size": learners, "producer_price_per_learner": money(wholesale / learners),
      "reseller_margin_rate": margin, "suggested_downstream_resale_price": money(resale), "resale_price_per_learner": money(resale / learners)
    }

if __name__ == "__main__":
    if len(sys.argv) != 2: raise SystemExit("Usage: pricing_model_v1.py assumptions.json")
    params = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(json.dumps(calculate(params), indent=2))
