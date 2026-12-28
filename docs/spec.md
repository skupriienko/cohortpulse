# cohortpulse Technical Specification

**Package:** `cohortpulse` (`cohortpulse`) · **Version:** `0.1.1`

## Problem Statement

Early-stage teams lack lightweight, zero-dependency tools to model RFM/churn/LTV, plan stakeholder persuasion, and test pitch objections.

## Architecture & Modules

- `cohort.py` — Weibull RFM/churn/LTV cohort modeler (`analyze_cohorts`, `parse_customers_csv`, `parse_customers_json`).
- `influence.py` — Multi-hop stakeholder influence path planner (`plan_influence_path`).
- `gracian.py` — Audience objection and framing simulator (`simulate_gracian_mirror`).
- `engine.py` — Integrated growth audit (`run_growth_audit`).

## Invariants & Verification

- Survival and churn probabilities remain bounded in `[0.0, 1.0]`.
- Influence path planner maximizes cumulative trust weight along simple paths.
