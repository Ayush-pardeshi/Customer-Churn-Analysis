
import json
import shutil
from pathlib import Path
from datetime import datetime

ROOT = Path("PowerBI_Backup_20261214")
REPORT = ROOT / "Customer_Churn_Dashboard.Report"

THEME = (
    REPORT
    / "StaticResources"
    / "SharedResources"
    / "BaseThemes"
    / "Fluent2-CY26SU10.json"
)

if not THEME.exists():
    raise FileNotFoundError(f"Theme file not found: {THEME}")

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

# Preserve the original theme before modifying it.
backup = THEME.with_name(
    f"Fluent2-CY26SU10_before_styling_{timestamp}.bak"
)
shutil.copy2(THEME, backup)

with THEME.open("r", encoding="utf-8") as f:
    theme = json.load(f)

# Professional corporate palette.
theme["dataColors"] = [
    "#17365D",
    "#2878B5",
    "#C75050",
    "#548B78",
    "#8296B0",
    "#E09B55",
    "#64748B",
    "#9B6B8E"
]

theme["foreground"] = "#263445"
theme["foregroundNeutralSecondary"] = "#64748B"
theme["foregroundNeutralTertiary"] = "#AAB4C0"
theme["foregroundNeutralLight"] = "#8290A2"

theme["background"] = "#F4F7FB"
theme["backgroundLight"] = "#FFFFFF"
theme["backgroundNeutral"] = "#E8EEF5"
theme["backgroundDark"] = "#DCE5EF"

theme["tableAccent"] = "#2878B5"
theme["shapeStroke"] = "#DCE3EC"

theme["good"] = "#548B78"
theme["neutral"] = "#E09B55"
theme["bad"] = "#C75050"

# Improve typography while retaining the theme's structure.
theme["textClasses"]["callout"] = {
    "fontSize": 25,
    "fontFace": "Segoe UI Semibold",
    "color": "#17365D"
}

theme["textClasses"]["title"] = {
    "fontSize": 14,
    "fontFace": "Segoe UI Semibold",
    "color": "#17365D"
}

theme["textClasses"]["header"] = {
    "fontSize": 12,
    "fontFace": "Segoe UI Semibold",
    "color": "#263445"
}

theme["textClasses"]["label"] = {
    "fontSize": 11,
    "fontFace": "Segoe UI",
    "color": "#64748B"
}

# Preserve all existing visualStyles definitions.
# The modified theme colors will be used by their color references.

with THEME.open("w", encoding="utf-8") as f:
    json.dump(theme, f, indent=2, ensure_ascii=False)

# Validate the saved JSON.
with THEME.open("r", encoding="utf-8") as f:
    validated = json.load(f)

assert validated["name"] == "Fluent2-CY26SU10"
assert len(validated["dataColors"]) == 8
assert "visualStyles" in validated

print("[OK] Corporate color palette applied.")
print("[OK] Typography updated.")
print("[OK] Existing visual styles preserved.")
print("[OK] Theme JSON validation passed.")
print(f"[BACKUP] {backup}")
print("[INFO] Power BI rendering still needs validation.")
