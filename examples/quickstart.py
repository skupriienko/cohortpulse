"""Quickstart example for cohortpulse."""

from cohortpulse import (
    CustomerRecord,
    InfluenceEdge,
    StakeholderNode,
    analyze_cohorts,
    plan_influence_path,
    simulate_gracian_mirror,
)


def main() -> None:
    cohorts = analyze_cohorts(
        [
            CustomerRecord(
                customer_id="c1", recency_days=5.0, frequency=12, monetary=500.0, cohort="q4"
            ),  # noqa: E501
            CustomerRecord(
                customer_id="c2", recency_days=180.0, frequency=1, monetary=40.0, cohort="q4"
            ),  # noqa: E501
        ]
    )
    assert cohorts  # noqa: S101

    path = plan_influence_path(
        nodes=[
            StakeholderNode("champion", receptivity=0.9),
            StakeholderNode("cfo", receptivity=0.5),
        ],  # noqa: E501
        edges=[InfluenceEdge("champion", "cfo", trust_weight=0.8)],
        source_id="champion",
        target_id="cfo",
    )
    assert path  # noqa: S101

    mirror = simulate_gracian_mirror("Our tool cuts cloud spend by 30% in 14 days.", persona="cfo")
    assert mirror  # noqa: S101
    print("cohortpulse quickstart passed:", list(cohorts.keys()))


if __name__ == "__main__":
    main()
