import pandas as pd

RISK_WEIGHTS = {
    "complaints": 0.20,
    "exam_findings": 0.30,
    "regulatory_incidents": 0.25,
    "rep_turnover": 0.15,
    "remediation": 0.10,
}


def classify_risk(score: float) -> str:
    if score < 25:
        return "Low"
    elif score < 50:
        return "Moderate"
    elif score < 75:
        return "High"
    return "Critical"


def calculate_risk(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df["risk_score"] = sum(
        df[column] * weight
        for column, weight in RISK_WEIGHTS.items()
    ).round(2)

    df["risk_category"] = df["risk_score"].apply(
        classify_risk
    )

    return df