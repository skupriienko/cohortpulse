"""Deterministic RFM, survival/churn, and LTV cohort modeling on CSV/JSON."""

from __future__ import annotations

import csv
import io
import math
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class CustomerRecord:
    """Single customer observation for RFM and LTV cohort modeling."""

    customer_id: str
    recency_days: float
    frequency: int
    monetary: float
    tenure_days: float = 365.0
    cohort: str = "default"


@dataclass(frozen=True, slots=True)
class ScoredCustomer:
    """RFM, survival, churn, and projected LTV for a customer."""

    customer_id: str
    cohort: str
    r_score: int
    f_score: int
    m_score: int
    segment: str
    survival_probability: float
    churn_probability: float
    projected_ltv: float

    def to_dict(self) -> dict[str, object]:
        """Serialize scored customer to JSON-safe dictionary."""
        return {
            "customer_id": self.customer_id,
            "cohort": self.cohort,
            "r_score": self.r_score,
            "f_score": self.f_score,
            "m_score": self.m_score,
            "segment": self.segment,
            "survival_probability": round(self.survival_probability, 6),
            "churn_probability": round(self.churn_probability, 6),
            "projected_ltv": round(self.projected_ltv, 2),
        }


def _quintile_scores(values: list[float], reverse: bool = False) -> list[int]:
    """Assign deterministic 1..5 scores based on rank order."""
    n = len(values)
    if n == 0:
        return []
    if n == 1:
        return [5]
    indexed = sorted(enumerate(values), key=lambda x: x[1], reverse=reverse)
    scores = [1] * n
    for rank, (orig_idx, _val) in enumerate(indexed):
        bucket = 1 + int((rank * 5) // n)
        scores[orig_idx] = min(max(bucket, 1), 5)
    return scores


def _classify_segment(r: int, f: int, m: int) -> str:
    if r >= 4 and f >= 4 and m >= 4:
        return "champions"
    if r >= 3 and f >= 3:
        return "loyal"
    if r >= 4 and f <= 2:
        return "new_promising"
    if r <= 2 and (f >= 3 or m >= 3):
        return "at_risk"
    return "hibernating"


def parse_customers_csv(csv_text: str) -> list[CustomerRecord]:
    """Parse customer records from CSV text."""
    reader = csv.DictReader(io.StringIO(csv_text))
    records: list[CustomerRecord] = []
    for row in reader:
        records.append(
            CustomerRecord(
                customer_id=str(row["customer_id"]),
                recency_days=float(row.get("recency_days", 0.0)),
                frequency=int(float(row.get("frequency", 1))),
                monetary=float(row.get("monetary", 0.0)),
                tenure_days=float(row.get("tenure_days", 365.0)),
                cohort=str(row.get("cohort", "default") or "default"),
            )
        )
    return records


def parse_customers_json(raw: list[dict[str, Any]]) -> list[CustomerRecord]:
    """Parse customer records from JSON list of dicts."""
    records: list[CustomerRecord] = []
    for item in raw:
        records.append(
            CustomerRecord(
                customer_id=str(item["customer_id"]),
                recency_days=float(item.get("recency_days", 0.0)),
                frequency=int(item.get("frequency", 1)),
                monetary=float(item.get("monetary", 0.0)),
                tenure_days=float(item.get("tenure_days", 365.0)),
                cohort=str(item.get("cohort", "default") or "default"),
            )
        )
    return records


def analyze_cohorts(
    records: list[CustomerRecord],
    expected_cycle_days: float = 90.0,
    shape: float = 1.2,
    horizon_months: float = 12.0,
) -> dict[str, Any]:
    """Compute RFM scores, survival/churn probabilities, LTV, and cohort summaries."""
    if not records:
        return {
            "customer_count": 0,
            "customers": [],
            "cohorts": {},
            "segments": {},
            "total_projected_ltv": 0.0,
        }

    cycle = max(float(expected_cycle_days), 1.0)
    k = max(float(shape), 0.1)
    horizon = max(float(horizon_months), 0.1)

    r_scores = _quintile_scores([max(c.recency_days, 0.0) for c in records], reverse=True)
    f_scores = _quintile_scores([float(max(c.frequency, 0)) for c in records], reverse=False)
    m_scores = _quintile_scores([max(c.monetary, 0.0) for c in records], reverse=False)

    scored: list[ScoredCustomer] = []
    cohorts: dict[str, dict[str, float]] = {}
    segments: dict[str, int] = {}

    for idx, rec in enumerate(records):
        r, f, m = r_scores[idx], f_scores[idx], m_scores[idx]
        seg = _classify_segment(r, f, m)
        recency = max(rec.recency_days, 0.0)
        survival = math.exp(-((recency / cycle) ** k))
        churn = 1.0 - survival

        tenure_months = max(rec.tenure_days / 30.0, 1.0)
        freq = max(rec.frequency, 1)
        aov = max(rec.monetary, 0.0) / float(freq)
        monthly_rate = float(freq) / tenure_months
        ltv = aov * monthly_rate * horizon * survival

        sc = ScoredCustomer(
            customer_id=rec.customer_id,
            cohort=rec.cohort,
            r_score=r,
            f_score=f,
            m_score=m,
            segment=seg,
            survival_probability=survival,
            churn_probability=churn,
            projected_ltv=ltv,
        )
        scored.append(sc)
        segments[seg] = segments.get(seg, 0) + 1

        c_agg = cohorts.setdefault(
            rec.cohort,
            {"count": 0.0, "sum_ltv": 0.0, "sum_churn": 0.0},
        )
        c_agg["count"] += 1.0
        c_agg["sum_ltv"] += ltv
        c_agg["sum_churn"] += churn

    cohort_summary = {
        name: {
            "count": int(agg["count"]),
            "mean_churn_probability": round(agg["sum_churn"] / agg["count"], 6),
            "total_projected_ltv": round(agg["sum_ltv"], 2),
        }
        for name, agg in sorted(cohorts.items())
    }
    total_ltv = sum(sc.projected_ltv for sc in scored)

    return {
        "customer_count": len(scored),
        "customers": [sc.to_dict() for sc in scored],
        "cohorts": cohort_summary,
        "segments": dict(sorted(segments.items())),
        "total_projected_ltv": round(total_ltv, 2),
    }
