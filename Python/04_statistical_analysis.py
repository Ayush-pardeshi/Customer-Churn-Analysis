
import pandas as pd
from pathlib import Path
from scipy.stats import chi2_contingency, ttest_ind

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_DIR / "Dataset" / "Cleaned" / "telco_churn_cleaned.csv"
REPORT_DIR = PROJECT_DIR / "Reports"
REPORT_PATH = REPORT_DIR / "statistical_test_results.txt"

df = pd.read_csv(DATA_PATH)

# Separate churned and retained customers
churned = df[df["Churn"] == "Yes"]
retained = df[df["Churn"] == "No"]

results = []

results.append("=" * 65)
results.append("CUSTOMER CHURN - STATISTICAL ANALYSIS")
results.append("=" * 65)

# Significance thresholds
alpha = 0.05
bonferroni_alpha = 0.05 / 5

results.append(f"\nStandard significance level: {alpha}")
results.append(f"Bonferroni-adjusted level: {bonferroni_alpha:.3f}")

# 1. Chi-square tests for categorical variables
categorical_columns = ["Contract", "PaymentMethod", "InternetService"]

results.append("\n\n1. CHI-SQUARE TESTS")
results.append("-" * 65)

for column in categorical_columns:
    contingency_table = pd.crosstab(df[column], df["Churn"])
    chi2, p_value, dof, expected = chi2_contingency(contingency_table)

    results.append(f"\nVariable: {column}")
    results.append(f"Chi-square statistic: {chi2:.4f}")
    results.append(f"Degrees of freedom: {dof}")
    results.append(f"P-value: {p_value:.8f}")

    if p_value < bonferroni_alpha:
        results.append("Result: Statistically significant after Bonferroni correction.")
    elif p_value < alpha:
        results.append("Result: Significant at 0.05, but not after Bonferroni correction.")
    else:
        results.append("Result: Not statistically significant.")

# 2. Welch's t-tests for numerical variables
results.append("\n\n2. WELCH'S T-TESTS")
results.append("-" * 65)

numerical_columns = ["tenure", "MonthlyCharges"]

for column in numerical_columns:
    churn_values = churned[column].dropna()
    retained_values = retained[column].dropna()

    statistic, p_value = ttest_ind(
        churn_values,
        retained_values,
        equal_var=False
    )

    results.append(f"\nVariable: {column}")
    results.append(f"Churned customer mean: {churn_values.mean():.2f}")
    results.append(f"Retained customer mean: {retained_values.mean():.2f}")
    results.append(f"T-statistic: {statistic:.4f}")
    results.append(f"P-value: {p_value:.8f}")

    if p_value < bonferroni_alpha:
        results.append("Result: Statistically significant after Bonferroni correction.")
    elif p_value < alpha:
        results.append("Result: Significant at 0.05, but not after Bonferroni correction.")
    else:
        results.append("Result: Not statistically significant.")

# 3. Interpretation note
results.append("\n\n3. INTERPRETATION")
results.append("-" * 65)
results.append("A p-value below the selected threshold indicates statistical evidence")
results.append("of an association or difference in this dataset.")
results.append("Statistical significance does not establish causation.")
results.append("Welch's t-test compares group means and does not prove why they differ.")

results.append("\n" + "=" * 65)
results.append("STATISTICAL ANALYSIS COMPLETED")
results.append("=" * 65)

report = "\n".join(results)

print(report)

REPORT_DIR.mkdir(parents=True, exist_ok=True)
REPORT_PATH.write_text(report, encoding="utf-8")

print(f"\nReport saved to: {REPORT_PATH}")
