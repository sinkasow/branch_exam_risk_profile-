import pytest

from app.berp.risk_calculation import RISK_WEIGHTS

pytestmark = pytest.mark.validation


def test_source_not_empty(branch_data):
    assert not branch_data.empty


def test_required_columns(branch_data):
    required = {"branch_id", "region", *RISK_WEIGHTS}

    assert required.issubset(branch_data.columns)


def test_no_duplicate_branches(branch_data):
    assert branch_data["branch_id"].is_unique


def test_no_missing_values(branch_data):
    assert not branch_data.isna().any().any()


@pytest.mark.parametrize("column", list(RISK_WEIGHTS))
def test_risk_factor_range(branch_data, column):
    assert branch_data[column].between(0, 100).all()