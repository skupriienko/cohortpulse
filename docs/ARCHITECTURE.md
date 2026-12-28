# Architecture — `cohortpulse`

**`cohortpulse`** (`v0.1.2`, `Apache-2.0`, `requires-python = ">=3.11"`, `dependencies = []`) predicts **customer churn** and aligns **B2B stakeholder persuasion** without external ML stacks. It combines **Weibull RFM/LTV cohort modeling**, **multi-hop influence path planning**, and **Gracian objection simulation** via CLI (`cohortpulse`) and Stdio MCP server (`cohortpulse-mcp`).

## Dual-Plane System Topology

```text
+------------------------------------------------------------------------------+
|                       Client & Agent Entrypoints                             |
|   CLI: cohortpulse (cohortpulse.cli:main)  |  MCP: cohortpulse-mcp           |
+--------------------------------------+---------------------------------------+
                                       |
                                       v
+------------------------------------------------------------------------------+
|                  Python Analytics Plane (src/cohortpulse/)                   |
|   Weibull RFM/LTV Model    — cohort retention, survival & churn prediction   |
|   Influence Path Planner   — multi-hop B2B stakeholder graph traversal       |
|   Gracian Objection Sim    — framing & objection stress-testing              |
|   Zero-Dependency Engine   — pure Python stdlib (no PyMC/NumPy required)     |
+--------------------+----------------------------------+----------------------+
                     |                                  |
                     v                                  v
+------------------------------------+  +--------------------------------------+
|   RFM / Cohort & Graph Inputs      |  |   Churn Forecast & Persuasion Plan   |
|   Recency, Frequency, Monetary     |  |   Deterministic LTV & risk segments  |
|   Stakeholder relationship edges   |  |   Multi-hop path + objection counters|
+--------------------+---------------+  +------------------+-------------------+
                     |                                     |
                     +------------------+------------------+
                                        v
+------------------------------------------------------------------------------+
|             Actionable Retention & Alignment Report (CLI / MCP)              |
|   Zero external ML stacks | Zero cloud telemetry | Local-first privacy       |
+------------------------------------------------------------------------------+
```

## Core Subsystems

### 1. Weibull RFM/LTV Cohort Modeling
- Models customer retention, survival curves, and churn probability using Weibull parameterization over Recency, Frequency, and Monetary (`RFM`) cohort summaries—with **zero external ML dependencies** (`dependencies = []`).

### 2. Multi-Hop Influence Path Planning
- Traverses directed B2B stakeholder graphs to find high-leverage multi-hop persuasion paths from current champions to final decision-makers.

### 3. Gracian Objection Simulation
- Simulates stakeholder objections and framing responses inspired by Balthasar Gracián's strategic maxims to prepare alignment conversations ahead of renewal or expansion reviews.

### 4. Zero-Dependency CLI & Stdio MCP Server
- Ships with `dependencies = []` (`requires-python = ">=3.11"`), `py.typed`, CLI (`cohortpulse`), and Stdio MCP server (`cohortpulse-mcp`).

## Key Source Modules & Symbols

| Module / Path | Primary Responsibility | Key Symbols / Contracts |
| :--- | :--- | :--- |
| `src/cohortpulse/` | Weibull RFM/LTV, influence graph & Gracian sim | `mutmut` target package |
| `src/cohortpulse/cli.py` | CLI entrypoint | `cohortpulse.cli:main` (`cohortpulse`) |
| `src/cohortpulse/mcp_server.py` | Stdio MCP server entrypoint | `cohortpulse.mcp_server:main` (`cohortpulse-mcp`) |
| `src/cohortpulse/py.typed` | PEP 561 strict typing marker | `mypy --strict` (`python_version = "3.11"`) |
| `tests/` | Unit & modeling test suites | `pytest -q`, `pythonpath = ["src", "."]` |

## AIAG-VDA FMEA Failure Mode Matrix

| Failure Mode | Potential Effect | Severity | Occurrence | Detection | Mitigation |
| :--- | :--- | :---: | :---: | :---: | :--- |
| Sparse cohort sample size | Noisy Weibull churn estimate | Medium | Medium | Medium | Document minimum cohort size assumptions |
| Missing uncertainty intervals | Overconfident LTV forecast | Medium | Medium | Medium | Pair with `pymc-marketing` for full Bayesian MCMC posteriors |
| Stale stakeholder edge weights | Misrouted B2B influence path | Medium | Medium | Low | Re-validate org graph prior to executive outreach |
| Expecting browser event SDK / replays | No clickstream capture | Low | Low | High | Pair with `PostHog` or `Mixpanel` for event ingestion |
| Non-deterministic tie-breaking | Flaky CLI/CI assertions | Low | Low | High | Deterministic sorting in pure-stdlib engine |
| Customer PII in cohort exports | Privacy compliance risk | High | Low | High | Run strictly locally with zero cloud egress |
| Warning regressions in tests | Silent deprecation break | Low | Low | High | `pytest -q` + `ruff` + `mypy --strict` |
| Misuse as automated email sender | Unwanted outreach | Low | Low | High | Read-only planning/simulation scope |

## Verification & Quality Gates

- **Tests:** `pytest` (`testpaths = ["tests"]`, `pythonpath = ["src", "."]`, `addopts = "-q"`).
- **Static Checks:** `ruff` (`line-length = 100`, `target-version = "py311"`, `select = ["E", "F", "I", "UP", "B", "SIM"]`), `mypy` (`strict = true`, `python_version = "3.11"`).
- **Mutation Testing:** `mutmut` targeting `src/cohortpulse` (`tests_dir = ["tests"]`).
- **License:** `Apache-2.0`.

## Operational & Scope Boundaries

- `cohortpulse` is a **zero-dependency Weibull RFM/LTV, influence-path, and objection-simulation kernel**.
- It does **not** run full Bayesian MCMC sampling (pair with `pymc-marketing`), capture browser clickstreams/session replays (pair with `PostHog`), or host enterprise BI dashboards (`Amplitude`, `Mixpanel`).

## Appendix: Package Metadata

- **Version:** `0.1.2` (`Development Status :: 4 - Beta`).
- **Python Support:** `3.11`, `3.12` (`dependencies = []`).
- **CLI Entrypoint:** `cohortpulse = "cohortpulse.cli:main"`.
- **MCP Entrypoint:** `cohortpulse-mcp = "cohortpulse.mcp_server:main"`.
- **Homepage:** `https://skupriienko.github.io/`.
- **Repository:** `https://github.com/skupriienko/cohortpulse`.
- **Interactive Lab:** `https://skupriienko.github.io/#ai-lab`.
- **Issue Tracker:** `https://github.com/skupriienko/cohortpulse/issues`.
- **Keywords:** `rfm`, `ltv`, `churn`, `cohort`, `influence-graph`, `framing`, `mcp`.
- **Build Backend:** `setuptools>=75.0.0`.
- **Typing Marker:** `cohortpulse = ["py.typed"]`.
- **Ruff Rules:** `E`, `F`, `I`, `UP`, `B`, `SIM`.
- **Mutation Target:** `src/cohortpulse`.
- **Zero Egress:** Processes cohort and stakeholder data strictly locally.
- **Maintainer:** Serhii Kupriienko (`@skupriienko`).
- **Documentation Sync:** Keep `README.md` matrix aligned with `docs/COMPETITIVE_RESEARCH.md`.
- **Review Cadence:** Re-evaluate `pymc-marketing`, `btyd`, and `PostHog` releases periodically.
- **License Note:** Permissive `Apache-2.0`.
- **Next Milestone:** Add optional CSV/JSON cohort export bridge from `PostHog` / `DuckDB`.
- **Weibull Retention:** Computes survival curves without PyMC or NumPy.
- **Influence Graph:** Traverses B2B stakeholder edges for persuasion planning.
- **Gracian Framing:** Simulates objections ahead of renewal conversations.
- **Strict Typing:** `mypy --strict` verified with `py.typed` exported.
- **Mutation Testing:** `mutmut` configured against `src/cohortpulse`.

