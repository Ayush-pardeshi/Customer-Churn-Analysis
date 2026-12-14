
import json
from pathlib import Path

output = Path("PowerBI_Backup_20261214/Customer_Churn_Corporate_Theme.json")
output.parent.mkdir(parents=True, exist_ok=True)

theme = {
    "$schema": "https://raw.githubusercontent.com/microsoft/powerbi-desktop-samples/main/Report%20Theme%20JSON%20Schema/reportThemeSchema-2.146.json",
    "name": "Customer Churn Corporate",
    "dataColors": [
        "#17365D",
        "#2878B5",
        "#C75050",
        "#548B78",
        "#8296B0",
        "#E09B55",
        "#64748B",
        "#9B6B8E"
    ],
    "background": "#F4F7FB",
    "foreground": "#263445",
    "tableAccent": "#2878B5",
    "good": "#548B78",
    "neutral": "#E09B55",
    "bad": "#C75050",
    "textClasses": {
        "callout": {
            "fontSize": 25,
            "fontFace": "Segoe UI Semibold",
            "color": "#17365D"
        },
        "title": {
            "fontSize": 14,
            "fontFace": "Segoe UI Semibold",
            "color": "#17365D"
        },
        "header": {
            "fontSize": 12,
            "fontFace": "Segoe UI Semibold",
            "color": "#263445"
        },
        "label": {
            "fontSize": 11,
            "fontFace": "Segoe UI",
            "color": "#64748B"
        }
    },
    "visualStyles": {
        "*": {
            "*": {
                "title": [
                    {
                        "show": True,
                        "fontSize": 14,
                        "titleWrap": True
                    }
                ],
                "background": [
                    {
                        "show": True,
                        "transparency": 0
                    }
                ],
                "border": [
                    {
                        "show": True,
                        "color": {
                            "solid": {
                                "color": "#DCE3EC"
                            }
                        },
                        "radius": 8
                    }
                ]
            }
        },
        "clusteredBarChart": {
            "*": {
                "legend": [
                    {
                        "show": False
                    }
                ],
                "categoryAxis": [
                    {
                        "innerPadding": 35
                    }
                ]
            }
        },
        "slicer": {
            "*": {
                "items": [
                    {
                        "padding": 6
                    }
                ]
            }
        }
    }
}

with output.open("w", encoding="utf-8") as f:
    json.dump(theme, f, indent=2)

with output.open("r", encoding="utf-8") as f:
    json.load(f)

print("[OK] Corporate theme JSON generated.")
print("[OK] JSON validation passed.")
print("[FILE]", output.resolve())
