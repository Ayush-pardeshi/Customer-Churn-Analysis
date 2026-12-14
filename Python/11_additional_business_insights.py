from pathlib import Path
import pandas as pd

ROOT = Path(r"C:\ayush\Customer_Churn_Analysis")
INPUT = ROOT / "Dataset" / "Cleaned" / "telco_churn_cleaned.csv"
OUT = ROOT / "Reports"
OUT.mkdir(parents=True, exist_ok=True)

if not INPUT.exists():
    raise FileNotFoundError(f"Cleaned dataset not found: {INPUT}")

df = pd.read_csv(INPUT)
required = ["tenure", "Churn", "MonthlyCharges", "OnlineSecurity", "TechSupport"]
missing = [c for c in required if c not in df.columns]
if missing:
    raise ValueError(f"Missing required columns: {missing}")

df["tenure"] = pd.to_numeric(df["tenure"], errors="coerce")
df["MonthlyCharges"] = pd.to_numeric(df["MonthlyCharges"], errors="coerce")
df["Churn"] = df["Churn"].astype(str).str.strip()
df = df[df["Churn"].isin(["Yes", "No"])].copy()

def summarize_churn(data, column, label):
    result = (
        data.groupby(column, dropna=False)
        .agg(
            Customers=("Churn", "size"),
            Churned_Customers=("Churn", lambda s: (s == "Yes").sum())
        )
        .reset_index()
    )
    result["Churn_Rate_Percent"] = (
        result["Churned_Customers"] / result["Customers"] * 100
    ).round(2)
    result = result.rename(columns={column: label})
    return result.sort_values("Churn_Rate_Percent", ascending=False)

# Tenure groups use transparent, fixed business-friendly ranges.
df["TenureGroup"] = pd.cut(
    df["tenure"],
    bins=[-1, 12, 24, 48, float("inf")],
    labels=["0-12 months", "13-24 months", "25-48 months", "49+ months"]
)
tenure = summarize_churn(df, "TenureGroup", "Tenure_Group")
tenure.to_csv(OUT / "insight_churn_by_tenure_group.csv", index=False)

security = summarize_churn(df, "OnlineSecurity", "Online_Security")
security.to_csv(OUT / "insight_churn_by_online_security.csv", index=False)

support = summarize_churn(df, "TechSupport", "Tech_Support")
support.to_csv(OUT / "insight_churn_by_tech_support.csv", index=False)

# Monthly charges attached to customers recorded as churned.
# This is a proxy for monthly charges associated with churned accounts,
# not verified revenue loss or future revenue forecast.
churned = df[df["Churn"] == "Yes"]
retained = df[df["Churn"] == "No"]
monthly_charges_proxy = churned["MonthlyCharges"].sum()
avg_churned_monthly = churned["MonthlyCharges"].mean()
avg_retained_monthly = retained["MonthlyCharges"].mean()

lines = [
    "CUSTOMER CHURN - ADDITIONAL BUSINESS INSIGHTS",
    "=" * 58,
    f"Dataset rows analyzed: {len(df):,}",
    "",
    "1. CHURN BY TENURE GROUP",
    "-" * 58,
    tenure.to_string(index=False),
    "",
    "2. CHURN BY ONLINE SECURITY",
    "-" * 58,
    security.to_string(index=False),
    "",
    "3. CHURN BY TECH SUPPORT",
    "-" * 58,
    support.to_string(index=False),
    "",
    "4. MONTHLY CHARGES ASSOCIATED WITH CHURNED CUSTOMERS",
    "-" * 58,
    f"Churned customers: {len(churned):,}",
    f"Sum of their recorded monthly charges: ${monthly_charges_proxy:,.2f}",
    f"Average monthly charges - churned: ${avg_churned_monthly:,.2f}",
    f"Average monthly charges - retained: ${avg_retained_monthly:,.2f}",
    "",
    "Interpretation note:",
    "The sum above is a monthly-charges proxy for accounts labelled as churned.",
    "It is NOT confirmed lost revenue, annualized revenue loss, or a forecast.",
    "These are descriptive associations and do not establish causation."
]

report = "\n".join(lines)
report_path = OUT / "additional_business_insights.txt"
report_path.write_text(report, encoding="utf-8")

print(report)
print("\n[OK] Created:")
print(OUT / "insight_churn_by_tenure_group.csv")
print(OUT / "insight_churn_by_online_security.csv")
print(OUT / "insight_churn_by_tech_support.csv")
print(report_path)
