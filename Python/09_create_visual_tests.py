
import json
from pathlib import Path

ROOT = Path(r"C:\ayush\Customer_Churn_Analysis")

VISUALS_DIR = (
    ROOT
    / "PowerBI_Backup_20261214"
    / "Customer_Churn_Dashboard.Report"
    / "definition"
    / "pages"
    / "ca59b10ebe1a4bd95cff"
    / "visuals"
)

TABLE = "telco_churn_cleaned"


def column_projection(column):
    return {
        "field": {
            "Column": {
                "Expression": {
                    "SourceRef": {"Entity": TABLE}
                },
                "Property": column
            }
        },
        "queryRef": f"{TABLE}.{column}",
        "nativeQueryRef": column,
        "active": True
    }


def measure_projection(measure):
    return {
        "field": {
            "Measure": {
                "Expression": {
                    "SourceRef": {"Entity": TABLE}
                },
                "Property": measure
            }
        },
        "queryRef": f"{TABLE}.{measure}",
        "nativeQueryRef": measure,
        "active": True
    }


def create_visual(name, visual_type, x, y, width, height, query_state):
    return {
        "$schema": (
            "https://developer.microsoft.com/json-schemas/"
            "fabric/item/report/definition/visualContainer/2.13.0/schema.json"
        ),
        "name": name,
        "position": {
            "x": x,
            "y": y,
            "z": 2,
            "height": height,
            "width": width,
            "tabOrder": 2
        },
        "visual": {
            "visualType": visual_type,
            "query": {
                "queryState": query_state
            },
            "drillFilterOtherVisuals": True
        }
    }


# Test 1: Contract slicer
slicer = create_visual(
    name="test_contract_slicer",
    visual_type="slicer",
    x=380,
    y=40,
    width=260,
    height=180,
    query_state={
        "Values": {
            "projections": [
                column_projection("Contract")
            ]
        }
    }
)

# Test 2: Churned customers by contract
chart = create_visual(
    name="test_churn_by_contract",
    visual_type="clusteredBarChart",
    x=40,
    y=250,
    width=600,
    height=350,
    query_state={
        "Category": {
            "projections": [
                column_projection("Contract")
            ]
        },
        "Y": {
            "projections": [
                measure_projection("Churned Customers")
            ]
        }
    }
)


def save_visual(name, data):
    folder = VISUALS_DIR / name

    if folder.exists():
        raise FileExistsError(
            f"Safety stop: visual folder already exists: {folder}"
        )

    folder.mkdir(parents=True)

    output = folder / "visual.json"

    with output.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    with output.open("r", encoding="utf-8") as f:
        verified = json.load(f)

    assert verified["name"] == name
    assert verified["visual"]["visualType"] in (
        "slicer",
        "clusteredBarChart"
    )

    print(f"[OK] Created: {output}")
    print("[OK] JSON validation passed.")


if not VISUALS_DIR.exists():
    raise FileNotFoundError(VISUALS_DIR)

save_visual("test_contract_slicer", slicer)
save_visual("test_churn_by_contract", chart)

print("\n[OK] Two test visuals generated.")
print("[INFO] Existing Total Customers card was not modified.")
print("[INFO] Original PowerBI project was not modified.")
