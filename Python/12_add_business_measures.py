
from pathlib import Path
from datetime import datetime
import shutil
import uuid

file = Path(
    r"PowerBI_Backup_20261214\Customer_Churn_Dashboard.SemanticModel"
    r"\definition\tables\telco_churn_cleaned.tmdl"
)

if not file.exists():
    raise FileNotFoundError(file)

text = file.read_text(encoding="utf-8")

# Prevent duplicate measure insertion.
measure_names = [
    "Churned Monthly Charges",
    "Average Charges - Churned",
    "Average Charges - Retained",
    "Monthly Charges Difference"
]

for name in measure_names:
    if f"measure '{name}'" in text:
        raise ValueError(f"Measure already exists: {name}")

# Preserve an independent backup before modification.
backup = file.with_name(
    file.stem + "_before_business_measures_" +
    datetime.now().strftime("%Y%m%d_%H%M%S") + ".bak"
)
shutil.copy2(file, backup)

measures = [
    (
        "Churned Monthly Charges",
        'CALCULATE(SUM(telco_churn_cleaned[MonthlyCharges]), '
        'telco_churn_cleaned[Churn] = "Yes")',
        "$#,0.00"
    ),
    (
        "Average Charges - Churned",
        'CALCULATE(AVERAGE(telco_churn_cleaned[MonthlyCharges]), '
        'telco_churn_cleaned[Churn] = "Yes")',
        "$#,0.00"
    ),
    (
        "Average Charges - Retained",
        'CALCULATE(AVERAGE(telco_churn_cleaned[MonthlyCharges]), '
        'telco_churn_cleaned[Churn] = "No")',
        "$#,0.00"
    ),
    (
        "Monthly Charges Difference",
        " [Average Charges - Churned] - "
        "[Average Charges - Retained]",
        "$#,0.00"
    )
]

blocks = []

for name, expression, fmt in measures:
    expression = expression.strip()

    block = (
        f"\tmeasure '{name}' = {expression}\n"
        f"\t\tformatString: {fmt}\n"
        f"\t\tdisplayFolder: Measures\n"
        f"\t\tlineageTag: {uuid.uuid4()}\n"
    )
    blocks.append(block)

insert_point = "\tcolumn customerID"

if insert_point not in text:
    raise ValueError("Could not find the customerID column insertion point.")

text = text.replace(
    insert_point,
    "\n".join(blocks) + "\n" + insert_point,
    1
)

file.write_text(text, encoding="utf-8")

# Validate inserted declarations and indentation.
updated = file.read_text(encoding="utf-8")

for name in measure_names:
    assert f"\tmeasure '{name}' =" in updated

print("[OK] Four business measures inserted.")
print("[OK] TMDL indentation verified.")
print("[OK] Original file backup:", backup)

for name in measure_names:
    print("[OK]", name)
