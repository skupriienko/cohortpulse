"""Multi-hop stakeholder persuasion path planner (#210 Influence Strategist)."""

from __future__ import annotations

import heapq
import math
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class StakeholderNode:
    """Stakeholder node with role and receptivity in [0.01, 1.0]."""

    node_id: str
    role: str = "stakeholder"
    receptivity: float = 0.7


@dataclass(frozen=True, slots=True)
class InfluenceEdge:
    """Directed trust edge between two stakeholders."""

    source: str
    target: str
    trust_weight: float = 0.7
    channel: str = "direct"


def plan_influence_path(
    nodes: list[StakeholderNode],
    edges: list[InfluenceEdge],
    source_id: str,
    target_id: str,
) -> dict[str, Any]:
    """Find the maximum-reliability multi-hop persuasion path via Dijkstra."""
    node_map: dict[str, StakeholderNode] = {n.node_id: n for n in nodes}
    if source_id not in node_map:
        node_map[source_id] = StakeholderNode(node_id=source_id, receptivity=1.0)
    if target_id not in node_map:
        return {
            "reachable": False,
            "path": [],
            "channels": [],
            "success_probability": 0.0,
            "bottleneck_edge": None,
        }

    if source_id == target_id:
        return {
            "reachable": True,
            "path": [source_id],
            "channels": [],
            "success_probability": 1.0,
            "bottleneck_edge": None,
        }

    adj: dict[str, list[InfluenceEdge]] = {}
    for edge in edges:
        adj.setdefault(edge.source, []).append(edge)

    dist: dict[str, float] = {source_id: 0.0}
    prev: dict[str, tuple[str, InfluenceEdge, float]] = {}
    heap: list[tuple[float, str]] = [(0.0, source_id)]

    while heap:
        cur_cost, u = heapq.heappop(heap)
        if cur_cost > dist.get(u, math.inf):
            continue
        if u == target_id:
            break
        for edge in adj.get(u, []):
            target_node = node_map.get(edge.target)
            if target_node is None:
                continue
            trust = min(max(edge.trust_weight, 1e-4), 1.0)
            recep = min(max(target_node.receptivity, 1e-4), 1.0)
            hop_prob = trust * recep
            step_cost = -math.log(hop_prob)
            new_cost = cur_cost + step_cost
            if new_cost < dist.get(edge.target, math.inf):
                dist[edge.target] = new_cost
                prev[edge.target] = (u, edge, hop_prob)
                heapq.heappush(heap, (new_cost, edge.target))

    if target_id not in dist:
        return {
            "reachable": False,
            "path": [],
            "channels": [],
            "success_probability": 0.0,
            "bottleneck_edge": None,
        }

    path: list[str] = []
    channels: list[str] = []
    hop_probs: list[tuple[str, str, float]] = []
    cur = target_id
    while cur != source_id:
        u, edge, h_prob = prev[cur]
        path.append(cur)
        channels.append(edge.channel)
        hop_probs.append((u, cur, h_prob))
        cur = u
    path.append(source_id)
    path.reverse()
    channels.reverse()
    hop_probs.reverse()

    bottleneck = min(hop_probs, key=lambda x: x[2]) if hop_probs else None
    success_prob = math.exp(-dist[target_id])

    return {
        "reachable": True,
        "path": path,
        "channels": channels,
        "success_probability": round(success_prob, 6),
        "bottleneck_edge": (
            {
                "source": bottleneck[0],
                "target": bottleneck[1],
                "hop_probability": round(bottleneck[2], 6),
            }
            if bottleneck is not None
            else None
        ),
    }
