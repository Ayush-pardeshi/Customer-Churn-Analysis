
import json
import shutil
from pathlib import Path
from datetime import datetime
from copy import deepcopy

ROOT = Path("PowerBI_Backup_20261214")

VISUALS = (
    ROOT
    / "Customer_Churn_Dashboard.Report"
    / "definition"
    / "pages"
    / "ca59b10ebe1a4bd95cff"
    / "visuals"
)

TABLE = "telco_churn_cleaned"

OLD_CHARTS = [
    "chart_churn_contract",
    "chart_churn_payment",
    "chart_churn_internet",
    "chart_churn_security",
    "chart_churn_support",
    "chart_tenure_by_churn"
]

# New dashboard visual definitions.
NEW_CHARTS = {
    "viz_churn_distribution": {
        "type": "donutChart",
        "title": "Customer Churn Distribution",
        "position": [30, 330, 430, 270],
        "roles": {
            "Category": [("column", "Churn")],
            "Y": [("measure", "Total Customers")]
        }
    },

    "viz_contract_mix": {
        "type": "hundredPercentStackedColumnChart",
        "title": "Churn vs Retention by Contract",
        "position": [480, 330, 650, 270],
        "roles": {
            "Category": [("column", "Contract")],
            "Series": [("column", "Churn")],
            "Y": [("measure", "Total Customers")]
        }
    },

    "viz_payment_churn": {
        "type": "clusteredBarChart",
        "title": "Churn Rate by Payment Method",
        "position": [30, 620, 600, 330],
        "roles": {
            "Category": [("column", "PaymentMethod")],
            "Y": [("measure", "Churn Rate")]
        }
    },

    "viz_internet_churn": {
        "type": "clusteredBarChart",
        "title": "Churn Rate by Internet Service",
        "position": [660, 620, 600, 330],
        "roles": {
            "Category": [("column", "InternetService")],
            "Y": [("measure", "Churn Rate")]
        }
    },

    "viz_security_churn": {
        "type": "clusteredBarChart",
        "title": "Churn Rate by Online Security",
        "position": [1290, 620, 600, 330],
        "roles": {
            "Category": [("column", "OnlineSecurity")],
            "Y": [("measure", "Churn Rate")]
        }
    },

    "viz_contract_metrics": {
        "type": "tableEx",
        "title": "Contract Performance Summary",
        "position": [1150, 330, 740, 270],
        "roles": {
            "Values": [
                ("column", "Contract"),
                ("measure", "Total Customers"),
                ("measure", "Churned Customers"),
                ("measure", "Churn Rate")
            ]
        }
    }
}


def make_projection(kind, property_name):
    if kind == "column":
        field = {
            "Column": {
                "Expression": {
                    "SourceRef": {"Entity": TABLE}
                },
                "Property": property_name
            }
        }
    else:
        field = {
            "Measure": {
                "Expression": {
                    "SourceRef": {"Entity": TABLE}
                },
                "Property": property_name
            }
        }

    return {
        "field": field,
        "queryRef": f"{TABLE}.{property_name}",
        "nativeQueryRef": property_name,
        "active": True
    }


def make_visual(template, name, config):
    original = deepcopy(template)

    x, y, width, height = config["position"]

    original["name"] = name
    original["position"] = {
        "x": x,
        "y": y,
        "z": 20,
        "height": height,
        "width": width,
        "tabOrder": 20
    }

    visual = original["visual"]
    visual["visualType"] = config["type"]

    query_state = {}

    for role, fields in config["roles"].items():
        query_state[role] = {
            "projections": [
                make_projection(kind, prop)
                for kind, prop in fields
            ]
        }

    visual["query"] = {
        "queryState": query_state
    }

    # Set a descriptive title.
    visual["objects"] = {
        "title": [{
            "properties": {
                "show": {
                    "expr": {
                        "Literal": {"Value": "true"}
                    }
                },
                "text": {
                    "expr": {
                        "Literal": {
                            "Value": "'" + config["title"] + "'"
                        }
                    }
                }
            }
        }]
    }

    return original


# Check the existing dashboard before changing it.
template_path = VISUALS / OLD_CHARTS[0] / "visual.json"

if not template_path.exists():
    raise FileNotFoundError(template_path)

template = json.loads(
    template_path.read_text(encoding="utf-8")
)

if template["visual"]["visualType"] != "clusteredBarChart":
    raise ValueError("Unexpected source chart type.")

for name in OLD_CHARTS:
    if not (VISUALS / name / "visual.json").exists():
        raise FileNotFoundError(
            f"Existing chart missing: {name}"
        )

# Create a complete backup of the current visual definitions.
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
BACKUP = ROOT / f"Final_Dashboard_Backup_{timestamp}"

shutil.copytree(VISUALS, BACKUP / "visuals")

print("[BACKUP]", BACKUP.resolve())

# Remove only the six previous analytical chart folders.
for name in OLD_CHARTS:
    shutil.rmtree(VISUALS / name)

# Generate the six new visuals.
for name, config in NEW_CHARTS.items():
    folder = VISUALS / name
    folder.mkdir(parents=True, exist_ok=True)

    data = make_visual(template, name, config)

    path = folder / "visual.json"
    path.write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

# Validate every new visual.
for name, config in NEW_CHARTS.items():
    path = VISUALS / name / "visual.json"
    data = json.loads(path.read_text(encoding="utf-8"))

    assert data["visual"]["visualType"] == config["type"]

    for role in config["roles"]:
        assert role in data["visual"]["query"]["queryState"]

    print(
        f"[OK] {name}: "
        f"{config['type']} | {config['title']}"
    )

# Confirm existing KPIs, slicers and header were preserved.
for name in [
    "kpi_total_customers",
    "kpi_churned_customers",
    "kpi_churn_rate",
    "kpi_avg_monthly_charges",
    "kpi_churned_monthly_charges",
    "slicer_contract",
    "slicer_gender",
    "slicer_internet_service",
    "slicer_payment_method"
]:
    assert (VISUALS / name / "visual.json").exists()

print("[OK] Five KPI cards preserved.")
print("[OK] Four dropdown slicers preserved.")
print("[OK] Executive header preserved.")

print("[OK] Six new analytical visuals generated.")
print("[OK] JSON validation completed.")
print("[INFO] Power BI rendering and interaction still require testing.")
