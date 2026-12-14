from pathlib import Path
import json
import shutil

ROOT = Path(r"C:\ayush\Customer_Churn_Analysis\PowerBI_Backup_20261214")
REPORT = ROOT / "Customer_Churn_Dashboard.Report"
PAGE_ID = "ca59b10ebe1a4bd95cff"
PAGE_DIR = REPORT / "definition" / "pages" / PAGE_ID
VISUALS_DIR = PAGE_DIR / "visuals"

if not (ROOT / "Customer_Churn_Dashboard.pbip").exists():
    raise FileNotFoundError("Backup PBIP file not found. Do not run this script against the original project.")
if not (PAGE_DIR / "page.json").exists():
    raise FileNotFoundError(f"Expected report page not found: {PAGE_DIR}")
if not (ROOT / "Customer_Churn_Dashboard.SemanticModel" / "definition" / "tables" / "telco_churn_cleaned.tmdl").exists():
    raise FileNotFoundError("Semantic model table file not found.")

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

def visual_base(name, visual_type, x, y, width, height, z):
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

def make_card(name, measure, x, y, width, height, z):
    obj = visual_base(name, "card", x, y, width, height, z)
    obj["visual"]["query"] = {
        "queryState": {
            "Values": {"projections": [measure_projection(measure)]}
        }
    }
    return obj

def make_slicer(name, column, x, y, width, height, z):
    obj = visual_base(name, "slicer", x, y, width, height, z)
    obj["visual"]["query"] = {
        "queryState": {
            "Values": {"projections": [column_projection(column)]}
        }
    }
    return obj

def make_bar(name, category, measure, x, y, width, height, z):
    obj = visual_base(name, "clusteredBarChart", x, y, width, height, z)
    obj["visual"]["query"] = {
        "queryState": {
            "Category": {"projections": [column_projection(category)]},
            "Y": {"projections": [measure_projection(measure)]}
        }
    }
    return obj

# Preserve the generated test layout in a separate folder before replacing it.
if VISUALS_DIR.exists():
    archive = PAGE_DIR / "visuals_test_archive"
    if archive.exists():
        shutil.rmtree(archive)
    shutil.copytree(VISUALS_DIR, archive)
    shutil.rmtree(VISUALS_DIR)
VISUALS_DIR.mkdir(parents=True, exist_ok=True)

visuals = [
    # KPI row
    make_card("kpi_total_customers", "Total Customers", 35, 35, 440, 145, 1),
    make_card("kpi_churned_customers", "Churned Customers", 505, 35, 440, 145, 2),
    make_card("kpi_churn_rate", "Churn Rate", 975, 35, 440, 145, 3),
    make_card("kpi_avg_monthly_charges", "Average Monthly Charges", 1445, 35, 440, 145, 4),

    # Interactive slicer row
    make_slicer("slicer_contract", "Contract", 35, 205, 440, 105, 5),
    make_slicer("slicer_gender", "gender", 505, 205, 440, 105, 6),
    make_slicer("slicer_internet_service", "InternetService", 975, 205, 440, 105, 7),
    make_slicer("slicer_payment_method", "PaymentMethod", 1445, 205, 440, 105, 8),

    # Three churn-rate comparison charts
    make_bar("chart_churn_rate_contract", "Contract", "Churn Rate", 35, 335, 595, 300, 9),
    make_bar("chart_churn_rate_payment", "PaymentMethod", "Churn Rate", 662, 335, 595, 300, 10),
    make_bar("chart_churn_rate_internet", "InternetService", "Churn Rate", 1289, 335, 595, 300, 11),

    # Customer profile comparison charts
    make_bar("chart_average_tenure_by_churn", "Churn", "Average Tenure", 35, 660, 910, 365, 12),
    make_bar("chart_monthly_charges_by_churn", "Churn", "Average Monthly Charges", 975, 660, 910, 365, 13),
]

for visual in visuals:
    folder = VISUALS_DIR / visual["name"]
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "visual.json"
    path.write_text(json.dumps(visual, indent=2), encoding="utf-8")
    # Verify that every generated file is valid JSON and has a visual query.
    loaded = json.loads(path.read_text(encoding="utf-8"))
    assert loaded["visual"]["query"]["queryState"]
    print(f"[OK] {visual['name']}")

# Ensure the page remains a single 16:9 canvas at 1920 x 1080.
page_path = PAGE_DIR / "page.json"
page = json.loads(page_path.read_text(encoding="utf-8"))
page["width"] = 1920
page["height"] = 1080
page["displayName"] = "Customer Churn Analysis"
page_path.write_text(json.dumps(page, indent=2), encoding="utf-8")

# Verify that the report still has exactly one page.
pages_path = REPORT / "definition" / "pages" / "pages.json"
pages = json.loads(pages_path.read_text(encoding="utf-8"))
page_order = pages.get("pageOrder", [])
if len(page_order) != 1:
    raise RuntimeError(f"Expected exactly one report page, found {len(page_order)}.")

print("\n[OK] Final dashboard layout generated.")
print("[OK] 4 KPI cards, 4 slicers, 5 charts.")
print("[OK] One page, 1920 x 1080 (16:9).")
print("[OK] Test visuals archived in visuals_test_archive.")
print("[INFO] JSON validation passed; Power BI rendering still needs to be checked.")
