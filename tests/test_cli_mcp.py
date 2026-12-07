"""Integration tests for CLI subcommands and MCP 2026-07-28 stdio server."""
from __future__ import annotations

import io
import json
from pathlib import Path

from predictive_cohort_funnel_autopilot.cli import main as cli_main
from predictive_cohort_funnel_autopilot.mcp_server import (
    MAX_STDIN_LINE_BYTES,
    PROTOCOL_VERSION,
    serve_stdio,
)


def test_cli_all_subcommands(tmp_path: Path) -> None:
    csv_file = tmp_path / "customers.csv"
    csv_file.write_text(
        "customer_id,recency_days,frequency,monetary,tenure_days,cohort\n"
        "c1,10,5,1200,180,2026-Q1\n",
        encoding="utf-8",
    )
    assert cli_main(["rfm-cohort", "--input", str(csv_file)]) == 0

    graph_file = tmp_path / "graph.json"
    graph_file.write_text(
        json.dumps(
            {
                "nodes": [{"node_id": "ae"}, {"node_id": "cfo", "receptivity": 0.8}],
                "edges": [{"source": "ae", "target": "cfo", "trust_weight": 0.9}],
            }
        ),
        encoding="utf-8",
    )
    rc_inf = cli_main(
        ["influence-path", "--source", "ae", "--target", "cfo", "--input", str(graph_file)]
    )
    assert rc_inf == 0

    pitch_file = tmp_path / "pitch.txt"
    pitch_file.write_text("ROI payback in 60 days with low risk.", encoding="utf-8")
    assert cli_main(["gracian-mirror", "--persona", "cfo", "--input", str(pitch_file)]) == 0

    bundle_file = tmp_path / "bundle.json"
    bundle_file.write_text(
        json.dumps(
            {
                "customers": [{"customer_id": "c1", "recency_days": 5, "monetary": 500}],
                "nodes": [{"node_id": "ae"}, {"node_id": "cfo"}],
                "edges": [{"source": "ae", "target": "cfo", "trust_weight": 0.8}],
                "source_id": "ae",
                "target_id": "cfo",
                "pitch_text": "ROI payback",
                "persona": "cfo",
            }
        ),
        encoding="utf-8",
    )
    assert cli_main(["growth-audit", "--input", str(bundle_file)]) == 0


def test_mcp_protocol_and_all_tools() -> None:
    requests = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
        {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {
                "name": "analyze_rfm_cohort",
                "arguments": {"customers": [{"customer_id": "c1", "recency_days": 5}]},
            },
        },
        {
            "jsonrpc": "2.0",
            "id": 4,
            "method": "tools/call",
            "params": {
                "name": "plan_influence_path",
                "arguments": {
                    "nodes": [{"node_id": "a"}, {"node_id": "b"}],
                    "edges": [{"source": "a", "target": "b", "trust_weight": 0.8}],
                    "source_id": "a",
                    "target_id": "b",
                },
            },
        },
        {
            "jsonrpc": "2.0",
            "id": 5,
            "method": "tools/call",
            "params": {
                "name": "simulate_gracian_mirror",
                "arguments": {"pitch_text": "ROI payback", "persona": "cfo"},
            },
        },
        {
            "jsonrpc": "2.0",
            "id": 6,
            "method": "tools/call",
            "params": {
                "name": "run_growth_audit",
                "arguments": {"bundle": {"pitch_text": "ROI", "persona": "cfo"}},
            },
        },
        {
            "jsonrpc": "2.0",
            "id": 7,
            "method": "tools/call",
            "params": {"name": "check_license_status", "arguments": {}},
        },
    ]
    stdin_buf = io.StringIO("\n".join(json.dumps(r) for r in requests) + "\n")
    stdout_buf = io.StringIO()
    assert serve_stdio(stdin=stdin_buf, stdout=stdout_buf) == 0
    responses = [json.loads(line) for line in stdout_buf.getvalue().splitlines() if line.strip()]
    assert len(responses) == 7
    assert responses[0]["result"]["protocolVersion"] == PROTOCOL_VERSION
    assert len(responses[1]["result"]["tools"]) == 5
    for idx in range(2, 7):
        assert responses[idx]["result"]["isError"] is False


def test_mcp_4mib_line_guard() -> None:
    oversized = "x" * (MAX_STDIN_LINE_BYTES + 10) + "\n"
    stdin_buf = io.StringIO(oversized)
    stdout_buf = io.StringIO()
    assert serve_stdio(stdin=stdin_buf, stdout=stdout_buf) == 0
    resp = json.loads(stdout_buf.getvalue().strip())
    assert resp["error"]["code"] == -32600
