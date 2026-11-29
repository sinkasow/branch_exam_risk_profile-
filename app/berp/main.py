from pathlib import Path

import pandas as pd

from app.berp.risk_calculation import calculate_risk


def main():
    df = pd.read_csv("data/branches.csv")

    result = calculate_risk(df)

    output = Path("outputs/branch_risk_profile.csv")
    output.parent.mkdir(parents=True, exist_ok=True)

    result.to_csv(output, index=False)

    print(result[
        ["branch_id", "risk_score", "risk_category"]
    ].to_string(index=False))


if __name__ == "__main__":
    main()