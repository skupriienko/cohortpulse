---
name: predictive-cohort-funnel-autopilot
description: Open-Core Apache-2.0 Predictive RFM/Churn/LTV Cohort Modeler, Multi-Hop Stakeholder Influence Strategist, and Gracian Audience Objection & Framing Simulator.
---

# predictive-cohort-funnel-autopilot

Run deterministic RFM, churn, and LTV cohort modeling on CSV/JSON, plan multi-hop stakeholder persuasion paths, and simulate audience objections and framing adjustments with zero runtime dependencies.

## CLI Usage

```bash
# Score RFM, churn risk, and LTV across customer cohorts (CSV or JSON)
predictive-cohort-funnel-autopilot rfm-cohort --horizon-months 12 --input customers.csv

# Plan highest-reliability multi-hop stakeholder persuasion path
predictive-cohort-funnel-autopilot influence-path --source ae --target cfo --input graph.json

# Simulate persona objections and reframing suggestions
predictive-cohort-funnel-autopilot gracian-mirror --persona cfo --input pitch.txt

# Run integrated B2B growth & framing audit
predictive-cohort-funnel-autopilot growth-audit --input bundle.json

# Start MCP stdio JSON-RPC 2.0 server (protocol 2026-07-28)
predictive-cohort-funnel-autopilot-mcp
```

## Consolidated Capabilities

1. `COHORT-RFM-01`: Deterministic RFM quintile scoring, Weibull churn survival, and LTV projection.
2. `INFLUENCE-210`: Multi-hop stakeholder persuasion path planner over trust/receptivity graphs.
3. `GRACIAN-298`: Persona-specific objection detector and reframing simulator.

## MCP Tools (`2026-07-28`)

- `analyze_rfm_cohort`: Compute RFM segments, churn probability, and LTV cohorts.
- `plan_influence_path`: Find optimal multi-hop persuasion path between stakeholders.
- `simulate_gracian_mirror`: Simulate objections and reframing for a target persona.
- `run_growth_audit`: Execute combined cohort, influence, and framing audit.
- `check_license_status`: Report Open-Core Apache-2.0 license status.
