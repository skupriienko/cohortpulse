"""CLI entrypoint for predictive-cohort-funnel-autopilot."""
from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from pathlib import Path

from .cohort import analyze_cohorts, parse_customers_csv, parse_customers_json
from .engine import run_growth_audit
from .gracian import simulate_gracian_mirror
from .influence import InfluenceEdge, StakeholderNode, plan_influence_path


def _read_text(path: str) -> str:
    if path == "-":
        return sys.stdin.read()
    return Path(path).read_text(encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    """Build CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog="predictive-cohort-funnel-autopilot",
        description="RFM/Churn/LTV Cohort Modeler, Influence Strategist, and Gracian's Mirror.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_rfm = sub.add_parser("rfm-cohort", help="Score RFM, churn, and LTV from CSV or JSON.")
    p_rfm.add_argument("--input", required=True, help="CSV/JSON path or '-' for stdin.")
    p_rfm.add_argument("--format", choices=["auto", "csv", "json"], default="auto")
    p_rfm.add_argument("--cycle-days", type=float, default=90.0)
    p_rfm.add_argument("--shape", type=float, default=1.2)
    p_rfm.add_argument("--horizon-months", type=float, default=12.0)

    p_inf = sub.add_parser("influence-path", help="Plan multi-hop stakeholder persuasion path.")
    p_inf.add_argument("--source", required=True, help="Initiator stakeholder ID.")
    p_inf.add_argument("--target", required=True, help="Target stakeholder ID.")
    p_inf.add_argument("--input", required=True, help="JSON graph path or '-' for stdin.")

    p_gracian = sub.add_parser("gracian-mirror", help="Simulate persona objections and framing.")
    p_gracian.add_argument("--persona", default="cfo", help="Target executive persona.")
    p_gracian.add_argument("--input", required=True, help="Pitch text path or '-' for stdin.")

    p_audit = sub.add_parser("growth-audit", help="Run integrated B2B growth and framing audit.")
    p_audit.add_argument("--input", required=True, help="JSON bundle path or '-' for stdin.")

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entrypoint returning exit status code."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)

    if args.command == "rfm-cohort":
        raw = _read_text(args.input)
        fmt = args.format
        if fmt == "auto":
            is_csv = args.input.endswith(".csv") or not raw.lstrip().startswith("[")
            fmt = "csv" if is_csv else "json"
        records = (
            parse_customers_csv(raw)
            if fmt == "csv"
            else parse_customers_json(list(json.loads(raw)))
        )
        res = analyze_cohorts(
            records,
            expected_cycle_days=args.cycle_days,
            shape=args.shape,
            horizon_months=args.horizon_months,
        )
        print(json.dumps(res, indent=2))
        return 0

    if args.command == "influence-path":
        graph = dict(json.loads(_read_text(args.input)))
        nodes = [
            StakeholderNode(
                node_id=str(n["node_id"]),
                role=str(n.get("role", "stakeholder")),
                receptivity=float(n.get("receptivity", 0.7)),
            )
            for n in graph.get("nodes", [])
        ]
        edges = [
            InfluenceEdge(
                source=str(e["source"]),
                target=str(e["target"]),
                trust_weight=float(e.get("trust_weight", 0.7)),
                channel=str(e.get("channel", "direct")),
            )
            for e in graph.get("edges", [])
        ]
        res = plan_influence_path(nodes, edges, source_id=args.source, target_id=args.target)
        print(json.dumps(res, indent=2))
        return 0

    if args.command == "gracian-mirror":
        pitch = _read_text(args.input)
        res = simulate_gracian_mirror(pitch, persona=args.persona)
        print(json.dumps(res, indent=2))
        return 0

    if args.command == "growth-audit":
        bundle = dict(json.loads(_read_text(args.input)))
        print(json.dumps(run_growth_audit(bundle), indent=2))
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
