
from pathlib import Path
import json
import shutil
from datetime import datetime

ROOT = Path(r"C:\ayush\Customer_Churn_Analysis")
REPORT = ROOT / "PowerBI_Backup_20261214" / "Customer_Churn_Dashboard.Report"
PAGE_ID = "ca59b10ebe1a4bd95cff"
PAGE = REPORT / "definition" / "pages" / PAGE_ID
VISUALS = PAGE / "visuals"

if not (ROOT / "PowerBI_Backup_20261214" / "Customer_Churn_Dashboard.pbip").exists():
    raise FileNotFoundError("Backup PBIP project not found.")

if not (PAGE / "page.json").exists():
    raise FileNotFoundError("Dashboard page not found.")

def column_projection(column):
    return {
        "field": {
            "Column": {
                "Expression": {"SourceRef": {"Entity": "telco_churn_cleaned"}},
                "Property": column
            }
        },
        "queryRef": f"telco_churn_cleaned.{column}",
        "nativeQueryRef": column,
        "active": True
    }

def measure_projection(measure):
    return {
        "field": {
            "Measure": {
                "Expression": {"SourceRef": {"Entity": "telco_churn_cleaned"}},
                "Property": measure
            }
        },
        "queryRef": f"telco_churn_cleaned.{measure}",
        "nativeQueryRef": measure,
        "active": True
    }

def base(name, visual_type, x, y, width, height, z):
    return {
        "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.13.0/schema.json",
        "name": name,
        "position": {
            "x": x, "y": y, "z": z,
            "height": height, "width": width,
            "tabOrder": z
        },
        "visual": {
            "visualType": visual_type,
            "drillFilterOtherVisuals": True
        }
    }

def card(name, measure, x, y, width, height, z):
    obj = base(name, "card", x, y, width, height, z)
    obj["visual"]["query"] = {
        "queryState": {
            "Values": {
                "projections": [measure_projection(measure)]
            }
        }
    }
    return obj

def slicer(name, column, x, y, width, height, z):
    obj = base(name, "slicer", x, y, width, height, z)
    obj["visual"]["query"] = {
        "queryState": {
            "Values": {
                "projections": [column_projection(column)]
            }
        }
    }
    return obj

def bar(name, category, measure, x, y, width, height, z):
    obj = base(name, "clusteredBarChart", x, y, width, height, z)
    obj["visual"]["query"] = {
        "queryState": {
            "Category": {
                "projections": [column_projection(category)]
            },
            "Y": {
                "projections": [measure_projection(measure)]
            }
        }
    }
    return obj

# Archive the currently working dashboard visuals.
if VISUALS.exists():
    archive = PAGE / (
        "visuals_previous_" + datetime.now().strftime("%Y%m%d_%H%M%S")
    )
    shutil.copytree(VISUALS, archive)
    shutil.rmtree(VISUALS)

VISUALS.mkdir(parents=True, exist_ok=True)

items = []

# Five executive KPI cards.
kpis = [
    ("kpi_total_customers", "Total Customers"),
    ("kpi_churned_customers", "Churned Customers"),
    ("kpi_churn_rate", "Churn Rate"),
    ("kpi_avg_monthly_charges", "Average Monthly Charges"),
    ("kpi_churned_monthly_charges", "Churned Monthly Charges")
]

for i, (name, measure) in enumerate(kpis):
    items.append(card(name, measure, 30 + i * 375, 25, 355, 125, i + 1))

# Four slicers.
filters = [
    ("slicer_contract", "Contract"),
    ("slicer_gender", "gender"),
    ("slicer_internet_service", "InternetService"),
    ("slicer_payment_method", "PaymentMethod")
]

for i, (name, column) in enumerate(filters):
    items.append(slicer(name, column, 30 + i * 470, 175, 440, 105, 10 + i))

# Six business analysis charts.
charts = [
    ("chart_churn_contract", "Contract", "Churn Rate"),
    ("chart_churn_payment", "PaymentMethod", "Churn Rate"),
    ("chart_churn_internet", "InternetService", "Churn Rate"),
    ("chart_churn_security", "OnlineSecurity", "Churn Rate"),
    ("chart_churn_support", "TechSupport", "Churn Rate"),
    ("chart_tenure_by_churn", "Churn", "Average Tenure")
]

positions = [
    (30, 315), (660, 315), (1290, 315),
    (30, 660), (660, 660), (1290, 660)
]

for i, ((name, category, measure), (x, y)) in enumerate(zip(charts, positions)):
    items.append(bar(name, category, measure, x, y, 600, 315, 20 + i))

# Write and validate all visual definitions.
for item in items:
    folder = VISUALS / item["name"]
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "visual.json"
    path.write_text(json.dumps(item, indent=2), encoding="utf-8")
    json.loads(path.read_text(encoding="utf-8"))

# Preserve one-page 1920 x 1080 canvas.
page_file = PAGE / "page.json"
page_data = json.loads(page_file.read_text(encoding="utf-8"))
page_data["width"] = 1920
page_data["height"] = 1080
page_data["displayName"] = "Customer Churn Analysis"
page_file.write_text(json.dumps(page_data, indent=2), encoding="utf-8")

pages_file = REPORT / "definition" / "pages" / "pages.json"
pages_data = json.loads(pages_file.read_text(encoding="utf-8"))

if len(pages_data.get("pageOrder", [])) != 1:
    raise RuntimeError("Report must contain exactly one page.")

print("[OK] Five KPI cards generated.")
print("[OK] Four slicers generated.")
print("[OK] Six analytical charts generated.")
print("[OK] All visual JSON files validated.")
print("[OK] One 1920 x 1080 page preserved.")
print("[OK] Previous dashboard visuals archived.")
print("[INFO] Power BI rendering still needs validation.")
