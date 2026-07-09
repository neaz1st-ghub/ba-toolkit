
"""
BA Toolkit - report.py
Release 0.1

Generate an Excel comparison report from ComparisonResult.
"""

from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font

from .models import ComparisonResult


def _autosize(ws):
    for col in ws.columns:
        length = max(len(str(c.value)) if c.value is not None else 0 for c in col)
        ws.column_dimensions[col[0].column_letter].width = min(length + 2, 50)


def generate_report(result: ComparisonResult, output_file: str = "reports/Comparison_Report.xlsx") -> str:
    wb = Workbook()

    ws = wb.active
    ws.title = "Dashboard"
    ws["A1"] = "BA Toolkit Comparison Report"
    ws["A1"].font = Font(bold=True, size=14)

    rows = [
        ("Modified Records", result.summary.modified_records),
        ("New Records", result.summary.new_records),
        ("Deleted Records", result.summary.deleted_records),
        ("Matched Records", result.summary.matched_records),
        ("Cell Changes", result.summary.total_cell_changes),
    ]
    r = 3
    for k, v in rows:
        ws.cell(row=r, column=1).value = k
        ws.cell(row=r, column=2).value = v
        r += 1
    _autosize(ws)

    ws2 = wb.create_sheet("Modified Records")
    ws2.append(["Primary Key", "Column", "Old Value", "New Value"])
    for record in result.modified_records:
        for cell in record.changed_cells:
            ws2.append([record.key, cell.column, cell.old_value, cell.new_value])
    _autosize(ws2)

    ws3 = wb.create_sheet("New Records")
    if result.new_records:
        headers = list(result.new_records[0].keys())
        ws3.append(headers)
        for row in result.new_records:
            ws3.append([row.get(h) for h in headers])
    _autosize(ws3)

    ws4 = wb.create_sheet("Deleted Records")
    if result.deleted_records:
        headers = list(result.deleted_records[0].keys())
        ws4.append(headers)
        for row in result.deleted_records:
            ws4.append([row.get(h) for h in headers])
    _autosize(ws4)

    ws5 = wb.create_sheet("Column Statistics")
    ws5.append(["Column", "Matched", "Mismatched", "Match %"])
    for s in result.column_statistics:
        ws5.append([s.column_name, s.matched, s.mismatched, s.match_percentage])
    _autosize(ws5)

    ws6 = wb.create_sheet("Validation Errors")
    ws6.append(["Category", "Message"])
    for e in result.validation_errors:
        ws6.append([e.category, e.message])
    _autosize(ws6)

    out = Path(output_file)
    out.parent.mkdir(parents=True, exist_ok=True)
    wb.save(out)
    return str(out)
