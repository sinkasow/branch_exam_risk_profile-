import pytest

from app.berp.risk_calculation import (
    calculate_risk,
    classify_risk,
    RISK_WEIGHTS,
)

pytestmark = pytest.mark.unit


def test_weights_sum_to_one():
    assert sum(RISK_WEIGHTS.values()) == pytest.approx(1.0)


def test_weighted_risk_score(sample_branch):
    result = calculate_risk(sample_branch)

    assert result["risk_score"].iloc[0] == pytest.approx(55.0)


def test_risk_category(sample_branch):
    result = calculate_risk(sample_branch)

    assert result["risk_category"].iloc[0] == "High"


@pytest.mark.parametrize("score, expected", [
    (0, "Low"),
    (24.99, "Low"),
    (25, "Moderate"),
    (49.99, "Moderate"),
    (50, "High"),
    (74.99, "High"),
    (75, "Critical"),
    (100, "Critical"),
])
def test_classification_boundaries(score, expected):
    assert classify_risk(score) == expected


def test_input_not_modified(sample_branch):
    calculate_risk(sample_branch)

    assert "risk_score" not in sample_branch.columns