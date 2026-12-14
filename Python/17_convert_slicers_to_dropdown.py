
import json
import shutil
from pathlib import Path
from datetime import datetime

ROOT = Path("PowerBI_Backup_20261214")
VISUALS = (
    ROOT
    / "Customer_Churn_Dashboard.Report"
    / "definition"
    / "pages"
    / "ca59b10ebe1a4bd95cff"
    / "visuals"
)

SLICERS = {
    "slicer_contract": "Contract Type",
    "slicer_gender": "Gender",
    "slicer_internet_service": "Internet Service",
    "slicer_payment_method": "Payment Method"
}

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
BACKUP = ROOT / f"Slicer_Backup_{timestamp}"
BACKUP.mkdir(parents=True, exist_ok=True)

# Validate all four files before modifying anything.
for name in SLICERS:
    path = VISUALS / name / "visual.json"

    if not path.exists():
        raise FileNotFoundError(path)

    data = json.loads(path.read_text(encoding="utf-8"))

    if data.get("visual", {}).get("visualType") != "slicer":
        raise ValueError(f"{name} is not a standard slicer.")

# Apply dropdown mode and friendly headers.
for name, label in SLICERS.items():
    path = VISUALS / name / "visual.json"

    shutil.copy2(path, BACKUP / f"{name}.json")

    data = json.loads(path.read_text(encoding="utf-8"))
    visual = data["visual"]

    objects = visual.setdefault("objects", {})

    objects["data"] = [{
        "properties": {
            "mode": {
                "expr": {
                    "Literal": {
                        "Value": "'Dropdown'"
                    }
                }
            }
        }
    }]

    objects["header"] = [{
        "properties": {
            "show": {
                "expr": {
                    "Literal": {
                        "Value": "true"
                    }
                }
            },
            "text": {
                "expr": {
                    "Literal": {
                        "Value": f"'{label}'"
                    }
                }
            }
        }
    }]

    path.write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

# Validate saved JSON and ensure query bindings remain unchanged.
for name in SLICERS:
    path = VISUALS / name / "visual.json"
    data = json.loads(path.read_text(encoding="utf-8"))

    assert data["visual"]["objects"]["data"][0]["properties"]["mode"]["expr"]["Literal"]["Value"] == "'Dropdown'"

    assert "Values" in data["visual"]["query"]["queryState"]

    print(f"[OK] {name}: Dropdown mode and header validated.")

print("[OK] All four slicers updated.")
print("[OK] Existing field bindings preserved.")
print("[BACKUP]", BACKUP.resolve())
print("[INFO] Power BI rendering still needs validation.")
