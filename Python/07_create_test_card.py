
import json
from pathlib import Path

project_root = Path(r"C:\ayush\Customer_Churn_Analysis")

visual_folder = (
    project_root
    / "PowerBI_Backup_20261214"
    / "Customer_Churn_Dashboard.Report"
    / "definition"
    / "pages"
    / "ca59b10ebe1a4bd95cff"
    / "visuals"
    / "test_total_customers"
)

visual_json = {
    "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.13.0/schema.json",
    "name": "test_total_customers",
    "position": {
        "x": 40,
        "y": 40,
        "z": 1,
        "height": 180,
        "width": 300,
        "tabOrder": 1
    },
    "visual": {
        "visualType": "card",
        "query": {
            "queryState": {
                "Values": {
                    "projections": [
                        {
                            "field": {
                                "Measure": {
                                    "Expression": {
                                        "SourceRef": {
                                            "Entity": "telco_churn_cleaned"
                                        }
                                    },
                                    "Property": "Total Customers"
                                }
                            },
                            "queryRef": "telco_churn_cleaned.Total Customers",
                            "nativeQueryRef": "Total Customers",
                            "active": True
                        }
                    ]
                }
            }
        },
        "drillFilterOtherVisuals": True
    }
}

visual_folder.mkdir(parents=True, exist_ok=True)

output_file = visual_folder / "visual.json"

with output_file.open("w", encoding="utf-8") as file:
    json.dump(visual_json, file, indent=2)

# Verify the saved JSON can be parsed.
with output_file.open("r", encoding="utf-8") as file:
    verified = json.load(file)

assert verified["visual"]["visualType"] == "card"
assert (
    verified["visual"]["query"]["queryState"]["Values"]
    ["projections"][0]["field"]["Measure"]["Property"]
    == "Total Customers"
)

print("[OK] Test card JSON created.")
print(f"[OK] File: {output_file}")
print("[OK] JSON validation passed.")
print("[INFO] Original PowerBI project was not modified.")
