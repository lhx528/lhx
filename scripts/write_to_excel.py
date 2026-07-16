"""Write Amazon listing results to an Excel file.

Usage:
  python write_to_excel.py '<json_data>' [--output <path>]

JSON format:
  {
    "title": "Product Title",
    "item_highlights": "USB-C, PPS Support",
    "description": "<p>...</p>",
    "bullet_points": ["BP1", "BP2", "BP3", "BP4", "BP5"],
    "generic_keywords": "keyword1 keyword2 ..."
  }

The script creates a single-row xlsx with one row per listing.
If no --output is given, auto-names the file with a timestamp.
"""

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

COLUMNS = [
    "Title",
    "Item Highlights",
    "Description",
    "Bullet Points 1",
    "Bullet Points 2",
    "Bullet Points 3",
    "Bullet Points 4",
    "Bullet Points 5",
    "Generic Keywords",
]

COLUMN_WIDTHS = [50, 30, 60, 50, 50, 50, 50, 50, 50]

HEADER_FILL = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
HEADER_FONT = Font(name="Microsoft YaHei", bold=True, color="FFFFFF", size=11)
BODY_FONT = Font(name="Microsoft YaHei", size=10)
WRAP_ALIGNMENT = Alignment(wrap_text=True, vertical="top")
HEADER_ALIGNMENT = Alignment(wrap_text=True, vertical="center", horizontal="center")
THIN_BORDER = Border(
    left=Side(style="thin"),
    right=Side(style="thin"),
    top=Side(style="thin"),
    bottom=Side(style="thin"),
)


def write_listing(data: dict, output_path: str) -> str:
    """Write a single listing to Excel. Returns the output path."""
    wb = Workbook()
    ws = wb.active
    ws.title = "Listing"

    # Write header row
    for col_idx, col_name in enumerate(COLUMNS, 1):
        cell = ws.cell(row=1, column=col_idx, value=col_name)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = HEADER_ALIGNMENT
        cell.border = THIN_BORDER

    # Set column widths
    for col_idx, width in enumerate(COLUMN_WIDTHS, 1):
        ws.column_dimensions[get_column_letter(col_idx)].width = width

    # Write data row
    row_values = [
        data.get("title", ""),
        data.get("item_highlights", ""),
        data.get("description", ""),
        data.get("bullet_points", [""] * 5)[0] if data.get("bullet_points") else "",
        data.get("bullet_points", [""] * 5)[1] if data.get("bullet_points") and len(data["bullet_points"]) > 1 else "",
        data.get("bullet_points", [""] * 5)[2] if data.get("bullet_points") and len(data["bullet_points"]) > 2 else "",
        data.get("bullet_points", [""] * 5)[3] if data.get("bullet_points") and len(data["bullet_points"]) > 3 else "",
        data.get("bullet_points", [""] * 5)[4] if data.get("bullet_points") and len(data["bullet_points"]) > 4 else "",
        data.get("generic_keywords", ""),
    ]

    for col_idx, value in enumerate(row_values, 1):
        cell = ws.cell(row=2, column=col_idx, value=value)
        cell.font = BODY_FONT
        cell.alignment = WRAP_ALIGNMENT
        cell.border = THIN_BORDER

    # Set row height for data row
    ws.row_dimensions[2].height = 120

    # Freeze header row
    ws.freeze_panes = "A2"

    wb.save(output_path)
    return output_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Write Amazon listing results to Excel.")
    parser.add_argument("json_data", help="JSON string with listing fields")
    parser.add_argument("--output", "-o", help="Output xlsx path (auto-named if omitted)")
    args = parser.parse_args()

    data = json.loads(args.json_data)

    # Determine output path
    if args.output:
        output_path = args.output
    else:
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = str(Path.cwd() / f"listing_{ts}.xlsx")

    result = write_listing(data, output_path)
    print(result)


if __name__ == "__main__":
    main()
