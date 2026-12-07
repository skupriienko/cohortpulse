# Predictive Cohort Funnel Autopilot

No-code predictive RFM/churn/LTV cohort modeler, multi-hop stakeholder influence strategist, and Gracian framing simulator.

[![CI](https://github.com/skupriienko/predictive-cohort-funnel-autopilot/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/predictive-cohort-funnel-autopilot/actions/workflows/ci.yml) [![Python 3.11+](https://img.shields.io/badge/python-3.11+-3776AB.svg?logo=python&logoColor=white)](https://www.python.org/) [![Zero Dependencies](https://img.shields.io/badge/dependencies-0%20runtime-2ea44f.svg)](pyproject.toml) [![MCP 2026-07-28](https://img.shields.io/badge/MCP-2026--07--28-6f42c1.svg)](https://modelcontextprotocol.io/) [![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE) [![Try Live](https://img.shields.io/badge/Try%20Live-skupriienko.github.io%2F%23ai--lab-ff69b4.svg)](https://skupriienko.github.io/#ai-lab)

## Why It Exists & First-Principles Architecture

Growth and B2B revenue teams need transparent, deterministic cohort economics and stakeholder alignment before running expensive campaigns. `predictive-cohort-funnel-autopilot` computes RFM segmentation, survival-curve churn, and LTV from CSV/JSON, plans multi-hop influence paths across stakeholder graphs, and simulates audience objections and framing strategies.

| Module | Responsibility |
| :--- | :--- |
| `cohort.py` | Deterministic RFM, survival/churn, and LTV cohort modeling on CSV/JSON |
| `influence.py` | Multi-hop stakeholder persuasion path planner (`plan_influence_path`) |
| `gracian.py` | Audience objection and framing simulator |
| `engine.py` | Unified growth and framing audit pipeline (`run_growth_audit`) |
| `cli.py` | CLI with `rfm-cohort`, `influence-path`, `gracian-mirror`, and `growth-audit` |
| `mcp_server.py` | Stdio JSON-RPC 2.0 MCP server (`2026-07-28`) |

## Installation

```bash
pip install "git+https://github.com/skupriienko/predictive-cohort-funnel-autopilot.git"
```

## CLI Quickstart

```bash
python -m predictive_cohort_funnel_autopilot.cli rfm-cohort --input customers.csv
python -m predictive_cohort_funnel_autopilot.cli influence-path --input stakeholders.json --source champion --target cfo
python -m predictive_cohort_funnel_autopilot.cli gracian-mirror --input pitch.json
python -m predictive_cohort_funnel_autopilot.cli growth-audit --input bundle.json
```

## Python API Quickstart

```python
from predictive_cohort_funnel_autopilot import (
    analyze_cohorts,
    plan_influence_path,
    run_growth_audit,
)

# Analyze customer records parsed from CSV or JSON
# cohort_summary = analyze_cohorts(records)
```

## MCP Server Configuration

`predictive-cohort-funnel-autopilot` ships a zero-dependency stdio JSON-RPC 2.0 MCP server (`2026-07-28`) exposing: `analyze_rfm_cohort`, `plan_influence_path`, `simulate_gracian_mirror`, `run_growth_audit`, `check_license_status`.

```json
{
  "mcpServers": {
    "predictive-cohort-funnel-autopilot": {
      "command": "predictive-cohort-funnel-autopilot-mcp",
      "args": []
    }
  }
}
```

## License

Licensed under **Apache-2.0** (see [LICENSE](LICENSE)).

- **Community Seed Tier:** Free for individuals, open-source projects, and organizations with `<200 employees` and `<$10M` annual revenue.
- **Commercial & Enterprise SLA:** Organizations exceeding those thresholds or requiring priority support, custom integrations, or compliance SLAs should review [LICENSE-COMMERCIAL.md](LICENSE-COMMERCIAL.md).
