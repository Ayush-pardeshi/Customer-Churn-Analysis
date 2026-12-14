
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

CHART_TITLES = {
    "chart_churn_contract": "Churn Rate by Contract Type",
    "chart_churn_payment": "Churn Rate by Payment Method",
    "chart_churn_internet": "Churn Rate by Internet Service",
    "chart_churn_security": "Churn Rate by Online Security",
    "chart_churn_support": "Churn Rate by Tech Support",
    "chart_tenure_by_churn": "Average Customer Tenure by Churn Status"
}

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
BACKUP = ROOT / f"Chart_Title_Backup_{timestamp}"
BACKUP.mkdir(parents=True, exist_ok=True)

# Validate every chart before making changes.
for name in CHART_TITLES:
    path = VISUALS / name / "visual.json"

    if not path.exists():
        raise FileNotFoundError(path)

    data = json.loads(path.read_text(encoding="utf-8"))

    if data.get("visual", {}).get("visualType") != "clusteredBarChart":
        raise ValueError(f"Unexpected visual type: {name}")

# Update titles while preserving the chart queries.
for name, title in CHART_TITLES.items():
    path = VISUALS / name / "visual.json"

    shutil.copy2(path, BACKUP / f"{name}.json")

    data = json.loads(path.read_text(encoding="utf-8"))
    visual = data["visual"]

    original_query = json.dumps(
        visual.get("query", {}),
        sort_keys=True
    )

    objects = visual.setdefault("objects", {})

    objects["title"] = [{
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
                        "Value": "'" + title + "'"
                    }
                }
            }
        }
    }]

    objects["subTitle"] = [{
        "properties": {
            "show": {
                "expr": {
                    "Literal": {
                        "Value": "false"
                    }
                }
            }
        }
    }]

    assert json.dumps(
        visual.get("query", {}),
        sort_keys=True
    ) == original_query

    path.write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

# Validate all saved files.
for name, title in CHART_TITLES.items():
    path = VISUALS / name / "visual.json"
    data = json.loads(path.read_text(encoding="utf-8"))

    saved_title = (
        data["visual"]["objects"]["title"][0]
        ["properties"]["text"]["expr"]["Literal"]["Value"]
    )

    assert saved_title == "'" + title + "'"
    assert "queryState" in data["visual"]["query"]

    print(f"[OK] {name}: {title}")

print("[OK] All six chart titles validated.")
print("[OK] Chart queries and data bindings preserved.")
print("[BACKUP]", BACKUP.resolve())
print("[INFO] Power BI rendering still needs validation.")
