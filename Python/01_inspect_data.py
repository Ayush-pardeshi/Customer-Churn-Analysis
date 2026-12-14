
import pandas as pd
from pathlib import Path

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATASET_PATH = PROJECT_DIR / "Dataset" / "Telco-Customer-Churn.csv"

# Load original dataset
df = pd.read_csv(DATASET_PATH)

print("=" * 60)
print("CUSTOMER CHURN DATASET INSPECTION")
print("=" * 60)

# 1. Dataset dimensions
print("\n1. DATASET SHAPE")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# 2. Column names
print("\n2. COLUMN NAMES")
print(df.columns.tolist())

# 3. Data types
print("\n3. DATA TYPES")
print(df.dtypes)

# 4. Missing values
print("\n4. MISSING VALUES")
print(df.isnull().sum())

# 5. Duplicate records
print("\n5. DUPLICATE RECORDS")
print("Duplicate rows:", df.duplicated().sum())
print("Duplicate customer IDs:", df["customerID"].duplicated().sum())

# 6. Churn distribution
print("\n6. CHURN DISTRIBUTION")
print(df["Churn"].value_counts())

print("\n7. CHURN PERCENTAGE")
print(
    (df["Churn"].value_counts(normalize=True) * 100).round(2)
)

# 8. Numerical summary
print("\n8. NUMERICAL SUMMARY")
print(df.describe())

print("\n" + "=" * 60)
print("DATASET INSPECTION COMPLETED")
print("=" * 60)
