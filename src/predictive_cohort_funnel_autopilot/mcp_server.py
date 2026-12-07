"""Zero-dependency Stdio JSON-RPC 2.0 MCP Server (protocolVersion 2026-07-28)."""
from __future__ import annotations

import json
import sys
from typing import Any, TextIO

from .cohort import analyze_cohorts, parse_customers_csv, parse_customers_json
from .engine import check_license_status, run_growth_audit
from .gracian import simulate_gracian_mirror
from .influence import InfluenceEdge, StakeholderNode, plan_influence_path

SERVER_NAME = "predictive-cohort-funnel-autopilot-mcp"
SERVER_VERSION = "0.1.0"
PROTOCOL_VERSION = "2026-07-28"
MAX_STDIN_LINE_BYTES = 4_194_304

TOOLS: list[dict[str, Any]] = [
    {
        "name": "analyze_rfm_cohort",
        "description": "Compute RFM scores, churn probability, and LTV across customer cohorts.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "customers": {"type": "array"},
                "csv_text": {"type": "string"},
                "expected_cycle_days": {"type": "number"},
                "shape": {"type": "number"},
                "horizon_months": {"type": "number"},
            },
        },
    },
    {
        "name": "plan_influence_path",
        "description": "Find maximum-reliability multi-hop persuasion path between stakeholders.",
        "inputSchema": {
            "type": "object",
            "required": ["nodes", "edges", "source_id", "target_id"],
            "properties": {
                "nodes": {"type": "array"},
                "edges": {"type": "array"},
                "source_id": {"type": "string"},
                "target_id": {"type": "string"},
            },
        },
    },
    {
        "name": "simulate_gracian_mirror",
        "description": "Simulate persona objections, readiness score, and reframing suggestions.",
        "inputSchema": {
            "type": "object",
            "required": ["pitch_text"],
            "properties": {
                "pitch_text": {"type": "string"},
                "persona": {"type": "string"},
            },
        },
    },
    {
        "name": "run_growth_audit",
        "description": "Run integrated cohort, influence path, and Gracian framing audit.",
        "inputSchema": {
            "type": "object",
            "required": ["bundle"],
            "properties": {"bundle": {"type": "object"}},
        },
    },
    {
        "name": "check_license_status",
        "description": "Return Open-Core Apache-2.0 license metadata.",
        "inputSchema": {"type": "object", "properties": {}},
    },
]


def _call_tool(name: str, args: dict[str, Any]) -> dict[str, Any]:
    if name == "analyze_rfm_cohort":
        if "csv_text" in args and args["csv_text"]:
            records = parse_customers_csv(str(args["csv_text"]))
        else:
            records = parse_customers_json(list(args.get("customers", [])))
        return analyze_cohorts(
            records,
            expected_cycle_days=float(args.get("expected_cycle_days", 90.0)),
            shape=float(args.get("shape", 1.2)),
            horizon_months=float(args.get("horizon_months", 12.0)),
        )

    if name == "plan_influence_path":
        nodes = [
            StakeholderNode(
                node_id=str(n["node_id"]),
                role=str(n.get("role", "stakeholder")),
                receptivity=float(n.get("receptivity", 0.7)),
            )
            for n in args["nodes"]
        ]
        edges = [
            InfluenceEdge(
                source=str(e["source"]),
                target=str(e["target"]),
                trust_weight=float(e.get("trust_weight", 0.7)),
                channel=str(e.get("channel", "direct")),
            )
            for e in args["edges"]
        ]
        return plan_influence_path(
            nodes,
            edges,
            source_id=str(args["source_id"]),
            target_id=str(args["target_id"]),
        )

    if name == "simulate_gracian_mirror":
        return simulate_gracian_mirror(
            str(args["pitch_text"]),
            persona=str(args.get("persona", "cfo")),
        )

    if name == "run_growth_audit":
        return run_growth_audit(dict(args["bundle"]))

    if name == "check_license_status":
        return check_license_status()

    raise ValueError(f"Unknown tool: {name}")


def handle_request(request: dict[str, Any]) -> dict[str, Any] | None:
    """Dispatch a single JSON-RPC 2.0 request."""
    req_id = request.get("id")
    method = request.get("method")
    params = request.get("params") or {}

    if method == "notifications/initialized":
        return None

    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": PROTOCOL_VERSION,
                "capabilities": {"tools": {}},
                "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
            },
        }

    if method == "ping":
        return {"jsonrpc": "2.0", "id": req_id, "result": {}}

    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}}

    if method == "tools/call":
        tool_name = str(params.get("name", ""))
        tool_args = dict(params.get("arguments") or {})
        try:
            payload = _call_tool(tool_name, tool_args)
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": json.dumps(payload)}],
                    "isError": False,
                },
            }
        except (KeyError, TypeError, ValueError) as exc:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": f"Tool error: {exc}"}],
                    "isError": True,
                },
            }

    return {
        "jsonrpc": "2.0",
        "id": req_id,
        "error": {"code": -32601, "message": f"Method not found: {method}"},
    }


def serve_stdio(stdin: TextIO | None = None, stdout: TextIO | None = None) -> int:
    """Run blocking stdio JSON-RPC 2.0 loop with 4 MiB line guard."""
    in_stream = stdin if stdin is not None else sys.stdin
    out_stream = stdout if stdout is not None else sys.stdout

    while True:
        raw_line = in_stream.readline(MAX_STDIN_LINE_BYTES + 1)
        if not raw_line:
            break
        if len(raw_line.encode("utf-8")) > MAX_STDIN_LINE_BYTES:
            while raw_line and not raw_line.endswith("\n"):
                raw_line = in_stream.readline(MAX_STDIN_LINE_BYTES)
            err_resp = {
                "jsonrpc": "2.0",
                "id": None,
                "error": {"code": -32600, "message": "Request exceeds 4 MiB line limit"},
            }
            out_stream.write(json.dumps(err_resp) + "\n")
            out_stream.flush()
            continue

        stripped = raw_line.strip()
        if not stripped:
            continue

        try:
            req = json.loads(stripped)
        except json.JSONDecodeError as exc:
            err_resp = {
                "jsonrpc": "2.0",
                "id": None,
                "error": {"code": -32700, "message": f"Parse error: {exc}"},
            }
            out_stream.write(json.dumps(err_resp) + "\n")
            out_stream.flush()
            continue

        if not isinstance(req, dict):
            err_resp = {
                "jsonrpc": "2.0",
                "id": None,
                "error": {"code": -32600, "message": "Invalid Request: expected JSON object"},
            }
            out_stream.write(json.dumps(err_resp) + "\n")
            out_stream.flush()
            continue

        resp = handle_request(req)
        if resp is not None:
            out_stream.write(json.dumps(resp) + "\n")
            out_stream.flush()

    return 0


def main() -> int:
    """Entrypoint for predictive-cohort-funnel-autopilot-mcp."""
    return serve_stdio()


if __name__ == "__main__":
    raise SystemExit(main())
