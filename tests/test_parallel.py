import pytest
import pandas as pd

from app.berp.risk_calculation import calculate_risk

pytestmark = pytest.mark.parallel


@pytest.fixture
def reconciliation(branch_data, legacy_data):
    current = calculate_risk(branch_data)

    merged = current.merge(
        legacy_data,
        on="branch_id",
        how="outer",
        suffixes=("_new", "_legacy"),
        indicator=True,
        validate="one_to_one",
    )

    merged["score_difference"] = (
        merged["risk_score_new"]
        - merged["risk_score_legacy"]
    ).abs()

    return merged


def test_branch_population(reconciliation):
    unmatched = reconciliation[
        reconciliation["_merge"] != "both"
    ]

    assert unmatched.empty, unmatched.to_string()


def test_risk_scores_match(reconciliation):
    discrepancies = reconciliation[
        reconciliation["score_difference"].gt(0.01)
        | reconciliation["score_difference"].isna()
    ]

    assert discrepancies.empty, discrepancies[
        [
            "branch_id",
            "risk_score_new",
            "risk_score_legacy",
            "score_difference",
        ]
    ].to_string(index=False)


def test_risk_categories_match(reconciliation):
    discrepancies = reconciliation[
        reconciliation["risk_category_new"]
        != reconciliation["risk_category_legacy"]
    ]

    assert discrepancies.empty, discrepancies.to_string()