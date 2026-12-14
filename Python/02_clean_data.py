
import pandas as pd
from pathlib import Path

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
INPUT_PATH = PROJECT_DIR / "Dataset" / "Telco-Customer-Churn.csv"
OUTPUT_DIR = PROJECT_DIR / "Dataset" / "Cleaned"
OUTPUT_PATH = OUTPUT_DIR / "telco_churn_cleaned.csv"

# Create output folder
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load raw data
df = pd.read_csv(INPUT_PATH)

print("Original dataset shape:", df.shape)

# Remove unnecessary spaces from column names and text values
df.columns = df.columns.str.strip()

for column in df.select_dtypes(include=["object", "str"]).columns:
    df[column] = df[column].str.strip()

# Convert TotalCharges to numeric
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"],
    errors="coerce"
)

# Check missing values after conversion
print("\nMissing values after conversion:")
print(df.isnull().sum())

# Check duplicate customer IDs
print("\nDuplicate customer IDs:", df["customerID"].duplicated().sum())

# Validate churn values
print("\nChurn categories:", df["Churn"].unique())

# Save cleaned dataset
df.to_csv(OUTPUT_PATH, index=False)

print("\nCleaned dataset shape:", df.shape)
print("Cleaned dataset saved to:", OUTPUT_PATH)

print("\nCleaning completed successfully.")
