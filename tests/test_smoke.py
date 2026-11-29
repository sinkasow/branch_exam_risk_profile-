import subprocess
import sys
from pathlib import Path

import pandas as pd
import pytest

pytestmark = pytest.mark.smoke

ROOT = Path(__file__).resolve().parents[1]


def test_pipeline_execution(tmp_path, branch_data):
    data_dir = tmp_path / "data"
    data_dir.mkdir()

    branch_data.to_csv(
        data_dir / "branches.csv", index=False
    )

    result = subprocess.run(
        [sys.executable, str(ROOT / "app/berp/main.py")],
        cwd=tmp_path,
        env={
            **__import__("os").environ,
            "PYTHONPATH": str(ROOT),
        },
        capture_output=True,
        text=True,
        timeout=60,
    )

    assert result.returncode == 0, result.stderr

    output = tmp_path / "outputs/branch_risk_profile.csv"

    assert output.exists()

    df = pd.read_csv(output)

    assert not df.empty
    assert len(df) == len(branch_data)
    assert "risk_score" in df.columns
    assert "risk_category" in df.columns
    assert df["risk_score"].between(0, 100).all()