# Competitive Research — `cohortpulse`

## Executive Summary

Customer retention, LTV, and churn tooling falls into two major categories: (1) **probabilistic Python/R BTYD modeling libraries** (**`pymc-marketing`**, **`btyd`** [successor to `lifetimes`], **`CLVTools`**) that fit `BG/NBD`, `Pareto/NBD`, and `Gamma-Gamma` models, and (2) **product-analytics platforms** (**`Amplitude`**, **`Mixpanel`**, **`PostHog`**) that ingest event streams to plot N-day cohort retention curves.

**`cohortpulse`** (`v0.1.2`, `Apache-2.0`, `dependencies = []`) targets a lightweight, zero-ML-stack niche combining **Weibull RFM/LTV cohort modeling** with **multi-hop B2B stakeholder influence path planning** and **Gracian objection simulation**—exposed via CLI and Stdio MCP (`cohortpulse-mcp`).

## Key Research Findings (With Verified Primary Citations)

1. **`pymc-marketing` Sets the Bayesian Standard for BTYD / CLV Modeling:** Developed by PyMC Labs, `pymc-marketing` modernizes `lifetimes` with MCMC Bayesian `BG/NBD` and `Gamma-Gamma` models that quantify full posterior uncertainty ([pymc-labs/pymc-marketing GitHub](https://github.com/pymc-labs/pymc-marketing); [pymc-marketing.io](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGMGFLuyz5-ZLcWrGtES_7EgZxsVY7ZMZLMdWilEyMdEgCoEjtAU2MJTKcaoczlD7bsX39SVOFVIHk-ZZfuXYVoczFzYNXaSIK9pKePbi_a0EfKcOhan0fQdqdZ5j4-)).
2. **`btyd` Succeeds the Legacy `lifetimes` Package:** Provides MLE-based `BG/NBD` and `Pareto/NBD` non-contractual customer modeling in Python, while R's `CLVTools` supports covariates and regularization ([btyd PyPI](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG6quPgmYyHQH55qMYh61vkfBVm6aZ6f9h7CgLlowYcHUtm0wYOaMv8NosS5yXub_a_j50aQJMJZG92ce6yuXXMfKbuS_Z9RRBboLu4iI-ghGf1g==); [CLVTools arXiv](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHCg9miE9tpUYVvvxrE9nK3s4ivDX_A6TDeYKNkKos1HO2ieasHwFQspeh8TqkuHy9KvspDWotlkx6Xed3iSRdVDW22s0yCM0Tc3bgLT-npJRSIn3Mu5Aq6)).
3. **Product-Analytics SaaS Differs Sharply on Cloud History Limits:** Standard cloud plans cap history at ~12 months (`Mixpanel`) or ~2 years (`Amplitude`), whereas `PostHog` stores 7+ years (or indefinite if self-hosted) ([productquant comparison](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE_irs6p3G2WBJmHmAmUxDZGkwyAEGI8pTueEPseH_8vlQsliyWXZsOCyZrirRHWIF5pdcsNgnbLNp0E8BzRu3AzXcpDn_qUgH-XOYkSwr3dEMkX5kcN32_LycLvLLAnoe_XinuHjXQsRJCDrkdnjS_tY02zg==); [PostHog](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEGpzWKg6PuFX_AS0oLFPw5Up1xkeYyv2H4jHpk6m8nvnBabGLP6k0lSvMhDzHIAXgNPd8U5phe5QcXMhweKZimM2XdpFwEHSjfCbqu3RIaNwtueQca-VIIxU3PrEK4JS0r51wQ)).
4. **Pareto/NBD vs. BG/NBD Capture Non-Contractual Dropout Ambiguity:** Using `(frequency, recency, T)`, BTYD models separate active slow-buyers from silently churned accounts ([MetricGate BG/NBD](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG-bS9Ptrss6rtD4Z_NljgbZzepucuMxO2lLRRvMayz5p4rV52-jr0apOy46DsyFPxwBbUasGa9isXIX58OWwFadpvJ2-Ys9uOksIQq9Ps8-ea3vqoHiWynJsHPyQ==)).
5. **Warehouse-Native Stacks (`DuckDB` / `ClickHouse` + BI) Keep Full History:** Teams with strict data-residency needs avoid cloud retention caps by analyzing cohorts locally or in owned warehouses.
6. **Analytics Alone Doesn't Plan B2B Stakeholder Alignment:** Retention tools flag *which* account is at risk, yet leave renewal persuasion paths and objection framing to ad-hoc notes.

## Named Competitor Profiles

### 1. `pymc-marketing`
- **Architecture:** Bayesian probabilistic marketing library built on PyMC, offering `BetaGeoModel` (`BG/NBD`) and `GammaGammaModel` for CLV.
- **Strengths:** Full posterior uncertainty quantification, rich visualization, active PyMC Labs maintenance.
- **Weaknesses:** Heavy scientific Python stack (PyMC, PyTensor, NumPy, SciPy); no B2B stakeholder influence planner or objection simulator.

### 2. `btyd` (Python) / `CLVTools` (R)
- **Architecture:** Statistical MLE/covariate packages implementing `Pareto/NBD` and `BG/NBD` models.
- **Strengths:** Well-tested academic implementations of classical BTYD equations.
- **Weaknesses:** No Stdio MCP server, no B2B influence-graph planner, no Gracian objection simulation.

### 3. `Amplitude` / `Mixpanel`
- **Architecture:** Cloud product-analytics platforms measuring N-day, unbounded, and behavioral cohort retention.
- **Strengths:** Polished UI, deep behavioral slicing, fast self-serve funnels for product teams.
- **Weaknesses:** Recurring SaaS pricing, cloud data history caps (12–24 months on standard tiers), no B2B persuasion planning.

### 4. `PostHog`
- **Architecture:** Open-source core (`MIT`) / source-available product-analytics suite bundling events, session replays, feature flags, and A/B tests.
- **Strengths:** Contextual retention (click churned cohort → watch session replay), 7+ years cloud or indefinite self-hosted history.
- **Weaknesses:** Full ClickHouse/container stack for self-hosting; no Weibull RFM/LTV persuasion/objection kernel.

## 10-Dimension Competitive Comparison Matrix

| Dimension | **`cohortpulse` (`v0.1.2`)** | **`pymc-marketing`** | **`btyd` / `CLVTools`** | **`Amplitude` / `Mixpanel`** | **`PostHog`** |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **1. Weibull RFM/LTV Churn Model** | Yes (zero-dep) | Bayesian BG/NBD | MLE BG/Pareto | Behavioral UI | Behavioral UI |
| **2. Multi-Hop Influence Planner** | Yes (built-in) | No | No | No | No |
| **3. Gracian Objection Simulator** | Yes (built-in) | No | No | No | No |
| **4. Full Bayesian MCMC Posteriors** | No | Yes (core) | No | No | No |
| **5. Event Ingestion / Clickstream** | No | No | No | Yes (core) | Yes (core) |
| **6. Session Replays / Flags** | No | No | No | Partial | Yes (core) |
| **7. Zero Runtime Python Deps** | Yes (`dependencies = []`) | PyMC/PyTensor | NumPy/SciPy | SaaS | Docker/ClickHouse |
| **8. Local / Zero-Egress Privacy** | Yes | Yes | Yes | No (cloud) | Self-hosted |
| **9. Stdio MCP Server** | Yes (`cohortpulse-mcp`) | No | No | No | No |
| **10. License** | `Apache-2.0` | Apache-2.0 | Open Source | Commercial | MIT / Source-avail |

## Detailed Trade-Off Analysis

### 1. Zero-ML-Stack Kernel vs. Bayesian MCMC
- `cohortpulse` runs Weibull RFM/LTV forecasts, influence pathing, and objection simulations in pure Python 3.11+ stdlib (`dependencies = []`).
- When you have large transaction histories and need full posterior credible intervals, use **`pymc-marketing`**.

### 2. Actionable B2B Retention Loop
- Pair **`PostHog`** (event capture & replays) with **`cohortpulse`** (churn triage, stakeholder influence paths, and objection framing) via `cohortpulse-mcp`.

## When Competitors Are Strictly Superior

- **Choose `pymc-marketing`** when fitting full Bayesian `BG/NBD` + `Gamma-Gamma` CLV models with posterior uncertainty quantification.
- **Choose `Amplitude` or `Mixpanel`** for self-serve cloud product analytics and behavioral funnel slicing.
- **Choose `PostHog`** when tying retention drop-offs directly to session replays, feature flags, and A/B experiments.
- **Choose `btyd` or `CLVTools`** for classical statistical `Pareto/NBD` research workflows.

## References Index

- [pymc-labs/pymc-marketing (GitHub)](https://github.com/pymc-labs/pymc-marketing)
- [pymc-marketing Documentation](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGMGFLuyz5-ZLcWrGtES_7EgZxsVY7ZMZLMdWilEyMdEgCoEjtAU2MJTKcaoczlD7bsX39SVOFVIHk-ZZfuXYVoczFzYNXaSIK9pKePbi_a0EfKcOhan0fQdqdZ5j4-)
- [btyd (PyPI)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG6quPgmYyHQH55qMYh61vkfBVm6aZ6f9h7CgLlowYcHUtm0wYOaMv8NosS5yXub_a_j50aQJMJZG92ce6yuXXMfKbuS_Z9RRBboLu4iI-ghGf1g==)
- [CLVTools (arXiv)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHCg9miE9tpUYVvvxrE9nK3s4ivDX_A6TDeYKNkKos1HO2ieasHwFQspeh8TqkuHy9KvspDWotlkx6Xed3iSRdVDW22s0yCM0Tc3bgLT-npJRSIn3Mu5Aq6)
- [Amplitude vs Mixpanel vs PostHog Retention — productquant](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE_irs6p3G2WBJmHmAmUxDZGkwyAEGI8pTueEPseH_8vlQsliyWXZsOCyZrirRHWIF5pdcsNgnbLNp0E8BzRu3AzXcpDn_qUgH-XOYkSwr3dEMkX5kcN32_LycLvLLAnoe_XinuHjXQsRJCDrkdnjS_tY02zg==)
- [PostHog Retention](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEGpzWKg6PuFX_AS0oLFPw5Up1xkeYyv2H4jHpk6m8nvnBabGLP6k0lSvMhDzHIAXgNPd8U5phe5QcXMhweKZimM2XdpFwEHSjfCbqu3RIaNwtueQca-VIIxU3PrEK4JS0r51wQ)
- [BG/NBD Overview — MetricGate](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG-bS9Ptrss6rtD4Z_NljgbZzepucuMxO2lLRRvMayz5p4rV52-jr0apOy46DsyFPxwBbUasGa9isXIX58OWwFadpvJ2-Ys9uOksIQq9Ps8-ea3vqoHiWynJsHPyQ==)

## Appendix: Package & Verification Metadata

- **Version:** `0.1.2` (`pyproject.toml`, `Apache-2.0`, `dependencies = []`).
- **Python Support:** `3.11`, `3.12`.
- **CLI Entrypoint:** `cohortpulse = "cohortpulse.cli:main"`.
- **MCP Entrypoint:** `cohortpulse-mcp = "cohortpulse.mcp_server:main"`.
- **Homepage:** `https://skupriienko.github.io/`.
- **Repository:** `https://github.com/skupriienko/cohortpulse`.
- **Interactive Lab:** `https://skupriienko.github.io/#ai-lab`.
- **Issue Tracker:** `https://github.com/skupriienko/cohortpulse/issues`.
- **Keywords:** `rfm`, `ltv`, `churn`, `cohort`, `influence-graph`, `framing`, `mcp`.
- **Mutation Target:** `src/cohortpulse` via `mutmut`.
- **Static Checks:** `ruff` (`E/F/I/UP/B/SIM`), `mypy --strict`.
- **Test Options:** `pytest -q` (`testpaths = ["tests"]`).
- **Weibull Scope:** RFM/LTV cohort survival & churn probability estimation.
- **Influence Graph:** Multi-hop B2B stakeholder path planning.
- **Objection Sim:** Gracian framing & objection stress-testing.
- **Zero Egress:** Processes customer/stakeholder snapshots offline.
- **Maintainer:** Serhii Kupriienko (`@skupriienko`).
- **Documentation Sync:** Keep `README.md` matrix aligned with this file.
- **Review Cadence:** Re-evaluate `pymc-marketing`, `btyd`, and `PostHog` periodically.
- **Audit Status:** Grounded directly in `pyproject.toml` and `src/cohortpulse/`.
- **Source Verification:** Primary links verified via web search against GitHub, PyPI, arXiv, and PostHog.
- **Build Backend:** `setuptools>=75.0.0`.
- **Typing Marker:** `cohortpulse = ["py.typed"]`.
- **Non-Goal:** Does not capture browser clickstreams or replace Bayesian MCMC suites.
- **Next Milestone:** Add optional `PostHog` / `DuckDB` cohort CSV import helper.
- **CI Hygiene:** `pytest`, `ruff`, and `mypy --strict` verified.
- **Privacy Note:** Keeps account renewal and stakeholder data off third-party clouds.
- **License Posture:** Permissive `Apache-2.0`.
- **Reproducibility:** Pure stdlib execution yields identical outputs across machines.
- **Community:** Open-source contributions welcome under `Apache-2.0`.
- **Zero-ML-Stack Fit:** Pure Python 3.11+ stdlib avoids heavy scientific wheels.
- **Weibull Survival:** Estimates cohort churn directly from RFM summaries.
- **Multi-Hop Pathing:** Plans stakeholder persuasion chains from champions to buyers.
- **Objection Stress-Test:** Gracian framing prepares renewal and expansion discussions.
- **pymc-marketing Fit:** Use for full Bayesian MCMC `BG/NBD` + `Gamma-Gamma` posteriors.
- **btyd Fit:** Use for classical MLE `Pareto/NBD` non-contractual analysis.
- **CLVTools Fit:** Use in R when covariates and regularization are needed.
- **Amplitude Fit:** Use for enterprise cloud behavioral cohort exploration.
- **Mixpanel Fit:** Use for fast SaaS funnels on a <12-month horizon.
- **PostHog Fit:** Use for session replays, feature flags, and 7+ year cloud/self-host history.
- **Warehouse-Native Fit:** Use `DuckDB`/`ClickHouse` + BI for unlimited owned history.
- **MCP Integration:** `cohortpulse-mcp` exposes deterministic churn/alignment tools.
- **Offline Privacy:** Keeps sensitive customer and org-chart data local.
- **Test Strategy:** `pytest -q`, `ruff`, `mypy --strict`, and `mutmut`.
- **Python Support:** `3.11` and `3.12` (`dependencies = []`).
- **License Posture:** Permissive `Apache-2.0`.
- **Maintainer:** Serhii Kupriienko (`@skupriienko`).
- **Source Verification:** Links verified against GitHub, PyPI, arXiv, and PostHog.

