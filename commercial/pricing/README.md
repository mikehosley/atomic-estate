# Component-based wholesale pricing model — v1

**Status:** illustrative working model; not an approved tariff, market quote, wage benchmark or financial forecast.

## Purpose

Price the components that make an instructional product possible, not an arbitrary finished-course outcome. One parameter file drives one reproducible calculation. Change inputs and rerun; calculation logic stays fixed.

## Components

1. Foundational, verified and teachable atoms.
2. Synthesis labour: combining, sequencing and adapting selected atoms.
3. Teacher compensation: delivery, preparation, assessment and feedback.
4. Overhead: platform, studio/voice infrastructure, administration, maintenance, quality assurance and distribution.
5. Optional downstream reseller margin.

## Formula and anti-double-counting rules

Let A be eligible atoms selected; ca be allocated replacement cost per atom; ma the atom multiplier; Hs and rs synthesis hours and loaded rate; ms the synthesis pricing multiplier; Ht total teacher hours; rt loaded teacher compensation; o overhead rate; q cohort size; d reseller margin.

- Atom charge = A × ca × ma.
- Synthesis charge = Hs × rs × ms.
- Teacher compensation = Ht × rt. This is ring-fenced, not residual profit.
- Overhead = o × (atom charge + synthesis charge + teacher compensation).
- Producer wholesale price = atom charge + synthesis charge + teacher compensation + overhead.
- Per-learner allocation = producer wholesale price ÷ cohort size.
- Optional resale price = producer wholesale price ÷ (1 − d), where d is a margin share of final resale price.

The 3× starting multiplier applies **only to the atom component**. Synthesis, teacher compensation and overhead remain visible line items. Do not add them again inside the atom multiplier.

## Initial single run: illustrative inputs

The companion JSON uses 12 eligible atoms at $2 allocated replacement cost each; atom multiplier 3.0; 2.5 synthesis hours at $30 loaded/hour; 9.5 teacher hours (6 delivery, 2 preparation, 1.5 assessment/feedback) at $25 loaded/hour; 20 learners; 15% overhead; and 20% downstream reseller margin.

These are synthetic demonstration values, **not Cambodian wage claims, actual project costs or market benchmarks**. Replace them with measured figures before commercial use.

Run from the repository root:

    python commercial/pricing/pricing_model_v1.py commercial/pricing/pricing-assumptions-v1.json

## Required evidence before adopting prices

- Defensible cost allocation for atom creation, verification, maintenance and rights clearance.
- Eligible atom count only; exclude quarantined, incomplete or unverified records.
- Actual synthesis time records and loaded labour rates.
- Teacher rates covering delivery, preparation, assessment, feedback and paid non-contact work.
- Actual cohort size and delivery model.
- Measured studio/voice, hosting, administration, maintenance, QA and distribution overhead.
- Contracted reseller economics, taxes, payment fees and territory-specific costs.
- Evidence of buyer willingness to pay and ability to pay teachers on time.

## Scope boundary

This is a component-pricing calculator. It is not a student-attainment model, school budget, employment contract, royalty agreement, country licence valuation or valuation of the $150,000 non-exclusive motherlode download. Those instruments remain separate.

The model does not decide whether the central supplier or local licensed operator employs and pays the teacher. The contract must identify the payer and protect the teacher allocation from being treated as optional.

## Limitations

The 3× analogy is a pricing hypothesis, not proof of competitiveness or profitability. The model currently demonstrates one cohort package. Atom weights, differentiated atom types, usage-based licences, multi-cohort discounts, taxes, FX, refunds, bad debt, partner tiers and recurring maintenance can be added as explicit parameters after the first cost evidence is collected.