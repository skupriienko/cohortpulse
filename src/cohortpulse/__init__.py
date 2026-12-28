"""cohortpulse: RFM/LTV, Influence Strategist, Gracian's Mirror."""

from __future__ import annotations

from .cohort import (
    CustomerRecord,
    ScoredCustomer,
    analyze_cohorts,
    parse_customers_csv,
    parse_customers_json,
)
from .engine import check_license_status, run_growth_audit
from .gracian import simulate_gracian_mirror
from .influence import InfluenceEdge, StakeholderNode, plan_influence_path

__all__ = [
    "CustomerRecord",
    "InfluenceEdge",
    "ScoredCustomer",
    "StakeholderNode",
    "analyze_cohorts",
    "check_license_status",
    "parse_customers_csv",
    "parse_customers_json",
    "plan_influence_path",
    "run_growth_audit",
    "simulate_gracian_mirror",
]

__version__ = "0.1.2"
