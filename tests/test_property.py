"""Property-based invariant tests for cohort, influence, and Gracian modules."""
from __future__ import annotations

import math
import random

from predictive_cohort_funnel_autopilot import (
    CustomerRecord,
    InfluenceEdge,
    StakeholderNode,
    analyze_cohorts,
    plan_influence_path,
    simulate_gracian_mirror,
)


def test_property_survival_plus_churn_equals_one() -> None:
    rng = random.Random(101)
    records = [
        CustomerRecord(
            customer_id=f"c{i}",
            recency_days=rng.uniform(0.0, 400.0),
            frequency=rng.randint(1, 30),
            monetary=rng.uniform(10.0, 5000.0),
            tenure_days=rng.uniform(30.0, 1000.0),
        )
        for i in range(20)
    ]
    res = analyze_cohorts(records)
    for c in res["customers"]:
        assert math.isclose(c["survival_probability"] + c["churn_probability"], 1.0, abs_tol=1e-5)
        assert 1 <= c["r_score"] <= 5
        assert 1 <= c["f_score"] <= 5
        assert 1 <= c["m_score"] <= 5
        assert c["projected_ltv"] >= 0.0


def test_property_influence_probability_in_unit_interval() -> None:
    rng = random.Random(202)
    for _ in range(15):
        nodes = [StakeholderNode(f"n{i}", receptivity=rng.uniform(0.1, 1.0)) for i in range(5)]
        edges = [
            InfluenceEdge(f"n{i}", f"n{j}", trust_weight=rng.uniform(0.1, 1.0))
            for i in range(5)
            for j in range(5)
            if i != j and rng.random() < 0.5
        ]
        res = plan_influence_path(nodes, edges, "n0", "n4")
        assert 0.0 <= res["success_probability"] <= 1.0


def test_property_gracian_score_bounded_0_to_100() -> None:
    for persona in ("cfo", "cto", "vp_sales", "founder", "security", "unknown"):
        res = simulate_gracian_mirror("roi cost architecture pipeline fast zero", persona=persona)
        assert 0.0 <= res["readiness_score"] <= 100.0
