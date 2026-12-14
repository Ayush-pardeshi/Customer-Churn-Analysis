
import json
import shutil
from pathlib import Path
from datetime import datetime

ROOT = Path("PowerBI_Backup_20261214")
PAGE = (
    ROOT
    / "Customer_Churn_Dashboard.Report"
    / "definition"
    / "pages"
    / "ca59b10ebe1a4bd95cff"
)

VISUALS = PAGE / "visuals"

if not VISUALS.exists():
    raise FileNotFoundError(f"Visual folder not found: {VISUALS}")

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
BACKUP = ROOT / f"Header_Changes_Backup_{timestamp}"

# Preserve every existing visual JSON before changing positions.
BACKUP.mkdir(parents=True, exist_ok=True)

for folder in VISUALS.iterdir():
    if folder.is_dir():
        source = folder / "visual.json"
        if source.exists():
            destination = BACKUP / folder.name
            destination.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, destination / "visual.json")

def load_visual(name):
    path = VISUALS / name / "visual.json"
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)

def save_visual(name, data):
    path = VISUALS / name / "visual.json"
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

# Reposition existing visuals without changing their queries.
for folder in VISUALS.iterdir():
    if not folder.is_dir():
        continue

    file = folder / "visual.json"
    if not file.exists():
        continue

    data = load_visual(folder.name)
    visual_type = data.get("visual", {}).get("visualType")
    position = data.get("position", {})

    if visual_type == "card":
        position.update({
            "y": 105,
            "height": 100
        })
        save_visual(folder.name, data)

    elif visual_type == "slicer":
        position.update({
            "y": 220,
            "height": 80
        })
        save_visual(folder.name, data)

    elif visual_type == "clusteredBarChart":
        if position.get("y", 0) < 500:
            position.update({
                "y": 330,
                "height": 315
            })
            save_visual(folder.name, data)

def make_textbox(name, y, height, text, font_size, color):
    folder = VISUALS / name
    folder.mkdir(parents=True, exist_ok=True)

    path = folder / "visual.json"

    if path.exists():
        raise FileExistsError(
            f"Refusing to overwrite existing visual: {path}"
        )

    visual = {
        "$schema": (
            "https://developer.microsoft.com/json-schemas/fabric/"
            "item/report/definition/visualContainer/2.13.0/schema.json"
        ),
        "name": name,
        "position": {
            "x": 30,
            "y": y,
            "z": 100,
            "height": height,
            "width": 1500,
            "tabOrder": 0
        },
        "visual": {
            "visualType": "textbox",
            "objects": {
                "general": [
                    {
                        "properties": {
                            "paragraphs": [
                                {
                                    "textRuns": [
                                        {
                                            "value": text,
                                            "textStyle": {
                                                "fontFamily": "Segoe UI",
                                                "fontSize": f"{font_size}px",
                                                "color": color
                                            }
                                        }
                                    ],
                                    "horizontalTextAlignment": "left"
                                }
                            ]
                        }
                    }
                ]
            },
            "drillFilterOtherVisuals": True
        }
    }

    with path.open("w", encoding="utf-8") as f:
        json.dump(visual, f, indent=2, ensure_ascii=False)

    with path.open("r", encoding="utf-8") as f:
        json.load(f)

make_textbox(
    "header_title",
    18,
    45,
    "CUSTOMER CHURN ANALYSIS",
    28,
    "#17365D"
)

make_textbox(
    "header_subtitle",
    62,
    28,
    "Customer retention | Churn patterns | Risk indicators",
    14,
    "#64748B"
)

# Validate all visual JSON files.
visual_files = list(VISUALS.glob("*/visual.json"))

for file in visual_files:
    with file.open("r", encoding="utf-8") as f:
        json.load(f)

assert len(visual_files) == 17

print("[OK] Executive title created.")
print("[OK] Subtitle created.")
print("[OK] Existing 15 visuals preserved.")
print("[OK] KPI, slicer and chart positions updated.")
print("[OK] All 17 visual JSON files validated.")
print("[BACKUP]", BACKUP.resolve())
print("[INFO] Power BI rendering still needs validation.")
