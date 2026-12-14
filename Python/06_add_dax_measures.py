
from pathlib import Path
from datetime import datetime
import shutil
import uuid

project = Path(__file__).resolve().parent.parent

model_file = (
    project
    / "PowerBI"
    / "Customer_Churn_Dashboard.SemanticModel"
    / "definition"
    / "tables"
    / "telco_churn_cleaned.tmdl"
)

if not model_file.exists():
    raise FileNotFoundError(f"Model file not found: {model_file}")

content = model_file.read_text(encoding="utf-8")

measures = [
    (
        "Total Customers",
        "COUNTROWS(telco_churn_cleaned)",
        "#,0"
    ),
    (
        "Churned Customers",
        'CALCULATE(COUNTROWS(telco_churn_cleaned), telco_churn_cleaned[Churn] = "Yes")',
        "#,0"
    ),
    (
        "Retained Customers",
        'CALCULATE(COUNTROWS(telco_churn_cleaned), telco_churn_cleaned[Churn] = "No")',
        "#,0"
    ),
    (
        "Churn Rate",
        "DIVIDE([Churned Customers], [Total Customers], 0)",
        "0.00%"
    ),
    (
        "Retention Rate",
        "DIVIDE([Retained Customers], [Total Customers], 0)",
        "0.00%"
    ),
    (
        "Average Monthly Charges",
        "AVERAGE(telco_churn_cleaned[MonthlyCharges])",
        '$#,0.00'
    ),
    (
        "Average Tenure",
        "AVERAGE(telco_churn_cleaned[tenure])",
        '0.0 "months"'
    ),
]

existing_names = [
    line.strip().removeprefix("measure ").strip("'")
    for line in content.splitlines()
    if line.strip().startswith("measure ")
]

new_names = [name for name, _, _ in measures]
duplicates = sorted(set(existing_names).intersection(new_names))

if duplicates:
    raise RuntimeError(
        "Some measures already exist. No changes made: "
        + ", ".join(duplicates)
    )

backup_dir = model_file.parent / "backups"
backup_dir.mkdir(exist_ok=True)

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
backup_file = backup_dir / f"telco_churn_cleaned_{timestamp}.tmdl.bak"
shutil.copy2(model_file, backup_file)

blocks = []

for name, expression, fmt in measures:
    blocks.append(
        f"        measure '{name}' = {expression}\n"
        f"                formatString: {fmt}\n"
        f"                displayFolder: Measures\n"
        f"                lineageTag: {uuid.uuid4()}\n"
    )

updated_content = content.rstrip() + "\n\n" + "\n".join(blocks) + "\n"

model_file.write_text(updated_content, encoding="utf-8")

# Verify that every intended measure was written.
saved_content = model_file.read_text(encoding="utf-8")

missing = [
    name for name in new_names
    if f"measure '{name}'" not in saved_content
]

if missing:
    shutil.copy2(backup_file, model_file)
    raise RuntimeError(
        "Verification failed. Original file restored. Missing: "
        + ", ".join(missing)
    )

print("=" * 60)
print("DAX MEASURE GENERATION")
print("=" * 60)
print(f"Measures added: {len(measures)}")

for name, _, _ in measures:
    print(f"  [OK] {name}")

print(f"\nBackup created: {backup_file}")
print("Verification: PASSED")
