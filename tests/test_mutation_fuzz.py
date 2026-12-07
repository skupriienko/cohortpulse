"""Mutation, boundary, and fuzz tests for predictive-cohort-funnel-autopilot."""
from __future__ import annotations

import random

from predictive_cohort_funnel_autopilot import (
    CustomerRecord,
    InfluenceEdge,
    StakeholderNode,
    analyze_cohorts,
    plan_influence_path,
    simulate_gracian_mirror,
)


def test_mutation_empty_cohorts_and_self_loop_influence() -> None:
    empty = analyze_cohorts([])
    assert empty["customer_count"] == 0
    assert empty["total_projected_ltv"] == 0.0

    self_plan = plan_influence_path([StakeholderNode("x")], [], "x", "x")
    assert self_plan["reachable"] is True
    assert self_plan["success_probability"] == 1.0


def test_mutation_zero_cycle_and_negative_values() -> None:
    records = [
        CustomerRecord("neg", recency_days=-5.0, frequency=0, monetary=-100.0, tenure_days=0.0)
    ]
    res = analyze_cohorts(records, expected_cycle_days=0.0, shape=0.0, horizon_months=0.0)
    assert res["customer_count"] == 1
    assert res["customers"][0]["projected_ltv"] == 0.0


def test_fuzz_influence_cyclic_graphs() -> None:
    rng = random.Random(303)
    for _ in range(20):
        nodes = [StakeholderNode(f"s{i}", receptivity=rng.uniform(0.0, 1.5)) for i in range(6)]
        edges = [
            InfluenceEdge(
                f"s{rng.randint(0, 5)}",
                f"s{rng.randint(0, 5)}",
                trust_weight=rng.uniform(0.0, 1.5),
            )
            for _ in range(12)
        ]
        res = plan_influence_path(nodes, edges, "s0", "s5")
        assert isinstance(res["reachable"], bool)


def test_fuzz_gracian_random_text() -> None:
    rng = random.Random(404)
    words = ["roi", "cost", "latency", "zero", "pipeline", "fast", "noise", "foo", "bar"]
    for _ in range(25):
        pitch = " ".join(rng.choice(words) for _ in range(rng.randint(0, 15)))
        res = simulate_gracian_mirror(pitch, persona=rng.choice(["cfo", "cto", "security"]))
        assert 0.0 <= res["readiness_score"] <= 100.0
