# predictive-cohort-funnel-autopilot

Zero-dependency Open-Core Apache-2.0 B2B growth modeling and stakeholder framing toolkit consolidating three BWI concepts:

1. **No-Code Predictive Marketing Autopilot** — Deterministic RFM (Recency, Frequency, Monetary) scoring, Weibull survival/churn risk estimation, and projected LTV cohort modeling from CSV or JSON.
2. **Influence Strategist (#210)** — Multi-hop stakeholder persuasion path planner using maximum-reliability Dijkstra routing over trust and receptivity weights.
3. **Gracian's Mirror (#298)** — Audience objection and framing simulator for `cfo`, `cto`, `vp_sales`, `founder`, and `security` personas.

## Quick Start

```bash
PYTHONPATH=src python -m predictive_cohort_funnel_autopilot.cli rfm-cohort --input customers.csv
PYTHONPATH=src python -m predictive_cohort_funnel_autopilot.cli influence-path --source rep --target cfo --input graph.json
PYTHONPATH=src python -m predictive_cohort_funnel_autopilot.cli gracian-mirror --persona cfo --input pitch.txt
PYTHONPATH=src python -m predictive_cohort_funnel_autopilot.cli growth-audit --input bundle.json

# Start Stdio MCP Server (protocolVersion 2026-07-28)
PYTHONPATH=src python -m predictive_cohort_funnel_autopilot.mcp_server
```

## Verification

```bash
PYTHONPATH=src pytest -W error
ruff check .
mypy --strict src
```
