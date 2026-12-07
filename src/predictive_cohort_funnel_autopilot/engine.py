"""Unified B2B growth and framing pipeline for predictive-cohort-funnel-autopilot."""
from __future__ import annotations

from typing import Any

from .cohort import analyze_cohorts, parse_customers_json
from .gracian import simulate_gracian_mirror
from .influence import InfluenceEdge, StakeholderNode, plan_influence_path


def run_growth_audit(bundle: dict[str, Any]) -> dict[str, Any]:
    """Run integrated RFM cohort modeling, influence path planning, and Gracian framing."""
    raw_customers = list(bundle.get("customers", []))
    records = parse_customers_json(raw_customers)
    cohort_res = analyze_cohorts(
        records,
        expected_cycle_days=float(bundle.get("expected_cycle_days", 90.0)),
        shape=float(bundle.get("shape", 1.2)),
        horizon_months=float(bundle.get("horizon_months", 12.0)),
    )

    raw_nodes = list(bundle.get("nodes", []))
    nodes = [
        StakeholderNode(
            node_id=str(n["node_id"]),
            role=str(n.get("role", "stakeholder")),
            receptivity=float(n.get("receptivity", 0.7)),
        )
        for n in raw_nodes
    ]
    raw_edges = list(bundle.get("edges", []))
    edges = [
        InfluenceEdge(
            source=str(e["source"]),
            target=str(e["target"]),
            trust_weight=float(e.get("trust_weight", 0.7)),
            channel=str(e.get("channel", "direct")),
        )
        for e in raw_edges
    ]
    source_id = str(bundle.get("source_id", ""))
    target_id = str(bundle.get("target_id", ""))
    influence_res = (
        plan_influence_path(nodes, edges, source_id=source_id, target_id=target_id)
        if source_id and target_id
        else {"reachable": False, "path": [], "channels": [], "success_probability": 0.0}
    )

    pitch_text = str(bundle.get("pitch_text", ""))
    persona = str(bundle.get("persona", "cfo"))
    gracian_res = simulate_gracian_mirror(pitch_text, persona=persona)

    return {
        "cohort_analysis": cohort_res,
        "influence_plan": influence_res,
        "gracian_mirror": gracian_res,
    }


def check_license_status() -> dict[str, str]:
    """Return Open-Core Apache-2.0 license metadata."""
    return {
        "package": "predictive-cohort-funnel-autopilot",
        "license": "Apache-2.0",
        "model": "open-core",
        "community_grant": "free for <200 employees and <$10M revenue",
    }
