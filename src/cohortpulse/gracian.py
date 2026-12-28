"""Audience objection and framing simulator (#298 Gracian's Mirror)."""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class PersonaCriterion:
    """Required proof point and objection template for an executive persona."""

    criterion_id: str
    keywords: tuple[str, ...]
    objection: str
    reframe: str
    weight: float


_PERSONA_CRITERIA: dict[str, tuple[PersonaCriterion, ...]] = {
    "cfo": (
        PersonaCriterion(
            criterion_id="roi_payback",
            keywords=("roi", "payback", "cost", "savings", "margin", "budget"),
            objection="Unclear payback period and net impact on operating margin.",
            reframe="Lead with 90-day payback math and unit-cost reduction per seat.",
            weight=0.40,
        ),
        PersonaCriterion(
            criterion_id="risk_downside",
            keywords=("risk", "contract", "cap", "churn", "guarantee", "audit"),
            objection="Downside exposure and lock-in risk are unquantified.",
            reframe="Frame a capped pilot with explicit exit criteria and measurable SLA.",
            weight=0.35,
        ),
        PersonaCriterion(
            criterion_id="benchmark_evidence",
            keywords=("case", "cohort", "percent", "ltv", "revenue", "proof"),
            objection="Claims lack empirical cohort or financial benchmark evidence.",
            reframe="Anchor projections in baseline cohort retention and realized LTV.",
            weight=0.25,
        ),
    ),
    "cto": (
        PersonaCriterion(
            criterion_id="architecture_deps",
            keywords=("architecture", "dependency", "dependencies", "zero", "api", "schema"),
            objection="Integration footprint and dependency risk are unspecified.",
            reframe="Highlight zero runtime dependencies and clean JSON/CLI/MCP boundaries.",
            weight=0.40,
        ),
        PersonaCriterion(
            criterion_id="latency_scale",
            keywords=("latency", "throughput", "scale", "deterministic", "p99", "memory"),
            objection="Latency bounds and deterministic behavior under load are missing.",
            reframe="Document worst-case complexity and deterministic offline execution.",
            weight=0.35,
        ),
        PersonaCriterion(
            criterion_id="security_tests",
            keywords=("security", "test", "strict", "audit", "verification", "isolated"),
            objection="Verification, type safety, and security posture are not addressed.",
            reframe="Cite strict typing, isolated execution, and reproducible test coverage.",
            weight=0.25,
        ),
    ),
    "vp_sales": (
        PersonaCriterion(
            criterion_id="pipeline_velocity",
            keywords=("pipeline", "conversion", "win", "velocity", "quota", "deal"),
            objection="No direct link to pipeline conversion or sales cycle compression.",
            reframe="Quantify stage-to-stage conversion lift and days shaved off close.",
            weight=0.45,
        ),
        PersonaCriterion(
            criterion_id="rep_adoption",
            keywords=("workflow", "crm", "adoption", "onboarding", "playbook", "rep"),
            objection="Reps may resist another tool outside their daily workflow.",
            reframe="Show zero-friction handoff into existing account playbooks.",
            weight=0.30,
        ),
        PersonaCriterion(
            criterion_id="buyer_champion",
            keywords=("champion", "stakeholder", "objection", "cfo", "exec"),
            objection="Missing enablement for champions to win internal CFO sign-off.",
            reframe="Attach a 1-page CFO business case and stakeholder map.",
            weight=0.25,
        ),
    ),
    "founder": (
        PersonaCriterion(
            criterion_id="time_to_value",
            keywords=("fast", "minutes", "days", "launch", "ship", "immediate"),
            objection="Time-to-value looks too slow for a lean team.",
            reframe="Emphasize same-day setup and immediate actionable output.",
            weight=0.45,
        ),
        PersonaCriterion(
            criterion_id="leverage",
            keywords=("automate", "autopilot", "leverage", "team", "growth", "retention"),
            objection="Unclear how this multiplies output without adding headcount.",
            reframe="Position as automated growth leverage replacing manual spreadsheet ops.",
            weight=0.55,
        ),
    ),
    "security": (
        PersonaCriterion(
            criterion_id="supply_chain",
            keywords=("zero", "dependencies", "sbom", "license", "apache", "offline"),
            objection="Third-party supply-chain and license exposure are unverified.",
            reframe="State zero external dependencies and Apache-2.0 provenance.",
            weight=0.50,
        ),
        PersonaCriterion(
            criterion_id="data_boundary",
            keywords=("local", "pii", "redacted", "boundary", "guard", "limit"),
            objection="Data egress and payload size boundaries are not specified.",
            reframe="Confirm local-only processing and 4 MiB payload guardrails.",
            weight=0.50,
        ),
    ),
}

_TOKEN_RE = re.compile(r"[a-z0-9_]+")


def simulate_gracian_mirror(pitch_text: str, persona: str = "cfo") -> dict[str, Any]:
    """Simulate persona objections, missing proof points, and reframing guidance."""
    norm_persona = persona.strip().lower()
    criteria = _PERSONA_CRITERIA.get(norm_persona, _PERSONA_CRITERIA["cfo"])
    tokens = set(_TOKEN_RE.findall(pitch_text.lower()))

    covered: list[str] = []
    objections: list[dict[str, str]] = []
    reframes: list[str] = []
    score = 0.0

    for crit in criteria:
        if any(kw in tokens for kw in crit.keywords):
            covered.append(crit.criterion_id)
            score += crit.weight * 100.0
        else:
            objections.append(
                {
                    "criterion": crit.criterion_id,
                    "severity": "high" if crit.weight >= 0.35 else "medium",
                    "objection": crit.objection,
                }
            )
            reframes.append(crit.reframe)

    return {
        "persona": norm_persona if norm_persona in _PERSONA_CRITERIA else "cfo",
        "readiness_score": round(score, 2),
        "covered_criteria": covered,
        "objections": objections,
        "recommended_reframes": reframes,
    }
