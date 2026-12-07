"""Unit tests for RFM/LTV cohorts, Influence Strategist, and Gracian's Mirror."""
from __future__ import annotations

import math

from predictive_cohort_funnel_autopilot import (
    CustomerRecord,
    InfluenceEdge,
    StakeholderNode,
    analyze_cohorts,
    parse_customers_csv,
    plan_influence_path,
    simulate_gracian_mirror,
)


def test_csv_parsing_and_rfm_segments() -> None:
    csv_text = (
        "customer_id,recency_days,frequency,monetary,tenure_days,cohort\n"
        "c1,5,20,5000,365,2026-Q1\n"
        "c2,180,1,100,365,2026-Q1\n"
    )
    records = parse_customers_csv(csv_text)
    res = analyze_cohorts(records)
    assert res["customer_count"] == 2
    assert res["total_projected_ltv"] > 0.0
    by_id = {c["customer_id"]: c for c in res["customers"]}
    assert by_id["c1"]["survival_probability"] > by_id["c2"]["survival_probability"]
    assert by_id["c1"]["projected_ltv"] > by_id["c2"]["projected_ltv"]


def test_influence_path_prefers_higher_reliability_route() -> None:
    nodes = [
        StakeholderNode("ae", "rep", 1.0),
        StakeholderNode("champion", "director", 0.9),
        StakeholderNode("skeptic", "vp", 0.2),
        StakeholderNode("cfo", "cfo", 0.8),
    ]
    edges = [
        InfluenceEdge("ae", "champion", 0.9, "slack"),
        InfluenceEdge("champion", "cfo", 0.9, "1on1"),
        InfluenceEdge("ae", "skeptic", 0.9, "email"),
        InfluenceEdge("skeptic", "cfo", 0.9, "email"),
    ]
    plan = plan_influence_path(nodes, edges, source_id="ae", target_id="cfo")
    assert plan["reachable"] is True
    assert plan["path"] == ["ae", "champion", "cfo"]
    assert plan["channels"] == ["slack", "1on1"]
    assert math.isclose(plan["success_probability"], 0.9 * 0.9 * 0.9 * 0.8, rel_tol=1e-5)


def test_influence_path_unreachable() -> None:
    nodes = [StakeholderNode("a"), StakeholderNode("b")]
    plan = plan_influence_path(nodes, [], source_id="a", target_id="b")
    assert plan["reachable"] is False
    assert plan["path"] == []


def test_gracian_mirror_cfo_objections_and_reframes() -> None:
    weak_pitch = "Our tool has a nice dashboard and modern colors."
    weak_res = simulate_gracian_mirror(weak_pitch, persona="cfo")
    assert weak_res["readiness_score"] == 0.0
    assert len(weak_res["objections"]) == 3

    strong_pitch = (
        "90-day ROI payback with capped pilot risk and verified cohort LTV revenue proof."
    )
    strong_res = simulate_gracian_mirror(strong_pitch, persona="cfo")
    assert strong_res["readiness_score"] == 100.0
    assert strong_res["objections"] == []


def test_analyze_cohorts_single_customer() -> None:
    res = analyze_cohorts([CustomerRecord("solo", recency_days=10, frequency=5, monetary=1000)])
    assert res["customer_count"] == 1
    assert res["customers"][0]["r_score"] == 5
