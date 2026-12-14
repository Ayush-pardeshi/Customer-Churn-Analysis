
from pathlib import Path
import shutil

root = Path(r"C:\ayush\Customer_Churn_Analysis")

target = (
    root
    / "PowerBI_Backup_20261214"
    / "Customer_Churn_Dashboard.SemanticModel"
    / "definition"
    / "tables"
    / "telco_churn_cleaned.tmdl"
)

backup = target.with_name("telco_churn_cleaned_before_indent_fix.tmdl.bak")

if not target.exists():
    raise FileNotFoundError(target)

if backup.exists():
    raise FileExistsError(
        f"Safety stop: backup already exists: {backup}"
    )

shutil.copy2(target, backup)

lines = target.read_text(encoding="utf-8").splitlines()
fixed = []
measure_count = 0
property_count = 0

for line in lines:
    if line.startswith("        measure "):
        line = "\t" + line[8:]
        measure_count += 1

    elif line.startswith("                ") and property_count >= 0:
        if line.lstrip().startswith(
            ("formatString:", "displayFolder:", "lineageTag:")
        ):
            line = "\t\t" + line[16:]
            property_count += 1

    fixed.append(line)

if measure_count != 7:
    raise RuntimeError(
        f"Expected 7 measure declarations; found {measure_count}. "
        "Original backup file has not been modified."
    )

if property_count != 21:
    raise RuntimeError(
        f"Expected 21 measure properties; found {property_count}. "
        "Original backup file has not been modified."
    )

target.write_text(
    "\n".join(fixed) + "\n",
    encoding="utf-8"
)

# Verify the corrected indentation.
verified = target.read_text(encoding="utf-8").splitlines()

assert sum(line.startswith("\tmeasure ") for line in verified) == 7
assert not any(line.startswith("        measure ") for line in verified)

print("[OK] Seven measure declarations corrected.")
print(f"[OK] Measure properties corrected: {property_count}")
print(f"[OK] Original backup preserved at: {backup}")
print("[OK] Indentation verification passed.")
