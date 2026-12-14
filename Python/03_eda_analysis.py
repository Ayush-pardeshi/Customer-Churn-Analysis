
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_DIR / "Dataset" / "Cleaned" / "telco_churn_cleaned.csv"
REPORT_DIR = PROJECT_DIR / "Reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

# Load cleaned data
df = pd.read_csv(DATA_PATH)

# Convert churn into a numeric indicator for calculations
df["ChurnFlag"] = df["Churn"].map({"Yes": 1, "No": 0})

sns.set_theme(style="whitegrid")

print("=" * 55)
print("CUSTOMER CHURN EXPLORATORY DATA ANALYSIS")
print("=" * 55)

# 1. Overall churn
print("\n1. OVERALL CHURN")
print(df["Churn"].value_counts())
print("\nChurn rate:", round(df["ChurnFlag"].mean() * 100, 2), "%")

# 2. Churn by contract
print("\n2. CHURN BY CONTRACT")
contract_churn = df.groupby("Contract")["ChurnFlag"].mean() * 100
print(contract_churn.round(2))

# 3. Churn by payment method
print("\n3. CHURN BY PAYMENT METHOD")
payment_churn = df.groupby("PaymentMethod")["ChurnFlag"].mean() * 100
print(payment_churn.sort_values(ascending=False).round(2))

# 4. Churn by internet service
print("\n4. CHURN BY INTERNET SERVICE")
internet_churn = df.groupby("InternetService")["ChurnFlag"].mean() * 100
print(internet_churn.round(2))

# 5. Average tenure by churn status
print("\n5. AVERAGE TENURE BY CHURN")
print(df.groupby("Churn")["tenure"].mean().round(2))

# 6. Average monthly charges by churn
print("\n6. AVERAGE MONTHLY CHARGES BY CHURN")
print(df.groupby("Churn")["MonthlyCharges"].mean().round(2))

# 7. Churn by contract chart
plt.figure(figsize=(9, 5))
sns.barplot(
    data=df,
    x="Contract",
    y="ChurnFlag",
    estimator="mean",
    errorbar=None
)
plt.title("Churn Rate by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Churn Rate")
plt.tight_layout()
plt.savefig(REPORT_DIR / "churn_by_contract.png", dpi=300)
plt.close()

# 8. Churn by payment method chart
plt.figure(figsize=(10, 5))
sns.barplot(
    data=df,
    x="PaymentMethod",
    y="ChurnFlag",
    estimator="mean",
    errorbar=None
)
plt.title("Churn Rate by Payment Method")
plt.xlabel("Payment Method")
plt.ylabel("Churn Rate")
plt.xticks(rotation=25, ha="right")
plt.tight_layout()
plt.savefig(REPORT_DIR / "churn_by_payment_method.png", dpi=300)
plt.close()

# 9. Tenure distribution chart
plt.figure(figsize=(9, 5))
sns.histplot(
    data=df,
    x="tenure",
    hue="Churn",
    bins=30,
    kde=True,
    element="step"
)
plt.title("Customer Tenure Distribution by Churn")
plt.xlabel("Tenure (Months)")
plt.tight_layout()
plt.savefig(REPORT_DIR / "tenure_distribution.png", dpi=300)
plt.close()

# 10. Monthly charges distribution
plt.figure(figsize=(9, 5))
sns.boxplot(
    data=df,
    x="Churn",
    y="MonthlyCharges"
)
plt.title("Monthly Charges by Churn Status")
plt.xlabel("Churn")
plt.ylabel("Monthly Charges")
plt.tight_layout()
plt.savefig(REPORT_DIR / "monthly_charges_by_churn.png", dpi=300)
plt.close()

print("\nCharts saved in:", REPORT_DIR)
print("\nEDA COMPLETED SUCCESSFULLY")
