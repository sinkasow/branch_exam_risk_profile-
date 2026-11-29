import pytest
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def sample_branch():
    return pd.DataFrame({
        "branch_id": ["BR001"],
        "region": ["East"],
        "complaints": [40],
        "exam_findings": [80],
        "regulatory_incidents": [60],
        "rep_turnover": [20],
        "remediation": [50],
    })


@pytest.fixture
def branch_data():
    return pd.read_csv(ROOT / "data/branches.csv")


@pytest.fixture
def legacy_data():
    return pd.read_csv(
        ROOT / "data/legacy_risk_profile.csv"
    )