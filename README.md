# cohortpulse

![Version](https://img.shields.io/badge/version-0.1.1-blue.svg) [![CI](https://github.com/skupriienko/cohortpulse/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/cohortpulse/actions/workflows/ci.yml) ![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg) ![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-green.svg)

Early-stage B2B teams need fast churn/LTV modeling, stakeholder persuasion paths, and pitch objection checks without provisioning heavy ML pipelines. `cohortpulse` delivers zero-dependency Weibull RFM/LTV cohort scoring, multi-hop influence path planning, and Gracian persona objection simulation.

## The Problem Heavy ML Pipelines for Early-Stage Cohorts

Early-stage B2B teams need fast churn/LTV modeling, stakeholder persuasion paths, and pitch objection checks without provisioning heavy ML pipelines. `cohortpulse` delivers zero-dependency Weibull RFM/LTV cohort scoring, multi-hop influence path planning, and Gracian persona objection simulation.

## Installation

```bash
pip install -e . --no-build-isolation --no-deps
```

## Quickstart

Deterministic `cohortpulse` workflows and examples for **Quickstart** are documented below.

### Python API (`examples/quickstart.py`)

```python
"""Quickstart example for cohortpulse."""

from cohortpulse import (
    CustomerRecord,
    InfluenceEdge,
    StakeholderNode,
    analyze_cohorts,
    plan_influence_path,
    simulate_gracian_mirror,
)


def main() -> None:
    cohorts = analyze_cohorts(
        [
            CustomerRecord(
                customer_id="c1", recency_days=5.0, frequency=12, monetary=500.0, cohort="q4"
            ),
            CustomerRecord(
                customer_id="c2", recency_days=180.0, frequency=1, monetary=40.0, cohort="q4"
            ),
        ]
    )
    assert cohorts

    path = plan_influence_path(
        nodes=[
            StakeholderNode("champion", receptivity=0.9),
            StakeholderNode("cfo", receptivity=0.5),
        ],
        edges=[InfluenceEdge("champion", "cfo", trust_weight=0.8)],
        source_id="champion",
        target_id="cfo",
    )
    assert path

    mirror = simulate_gracian_mirror("Our tool cuts cloud spend by 30% in 14 days.", persona="cfo")
    assert mirror
    print("cohortpulse quickstart passed:", list(cohorts.keys()))


if __name__ == "__main__":
    main()
```

Run the verified example:

```bash
python examples/quickstart.py
```

### CLI

```bash
cohortpulse --help
```

Available subcommands: `rfm-cohort`, `influence-path`, `gracian-mirror`, `growth-audit`

### MCP Server (Stdio JSON-RPC 2.0)

```json
{
  "mcpServers": {
    "cohortpulse": {
      "command": "cohortpulse-mcp",
      "args": []
    }
  }
}
```

## Technical Architecture & Specialist Reference

Full technical specification: [docs/spec.md](docs/spec.md)

- `cohort.py` — Weibull RFM/churn/LTV cohort modeler (`analyze_cohorts`, `parse_customers_csv`, `parse_customers_json`).
- `influence.py` — Multi-hop stakeholder influence path planner (`plan_influence_path`).
- `gracian.py` — Audience objection and framing simulator (`simulate_gracian_mirror`).
- `engine.py` — Integrated growth audit (`run_growth_audit`).

### Verification

```bash
pytest -q
```

## Competitive Comparison Matrix

| Capability | `cohortpulse` | Data Warehouse + ML | Spreadsheets |
| :--- | :--- | :--- | :--- |
| Weibull RFM/LTV cohort scoring | Yes (zero-dep) | Heavy infra | Brittle macros |
| Multi-hop influence path planning | Yes | Custom scripts | Manual |
| Gracian persona objection check | Yes | No | No |
| Stdio MCP server | Yes (`cohortpulse-mcp`) | No | No |

See [docs/COMPETITIVE_RESEARCH.md](docs/COMPETITIVE_RESEARCH.md) and [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## When NOT to Use

Do not use `cohortpulse` for petabyte-scale data-warehouse ETL or real-time ad-bidding.

## Maintainer

Serhii Kupriienko (@skupriienko) — https://github.com/skupriienko · https://skupriienko.github.io/

## License

Licensed under **Apache-2.0**. See [LICENSE](LICENSE) for details.
