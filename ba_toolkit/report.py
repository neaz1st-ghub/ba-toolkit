
"""
BA Toolkit
Version: 0.2 RC1

Report generation module.
"""

from datetime import datetime
from dbm import error
from pathlib import Path
from unittest import result

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

from .models import ComparisonResult

SUCCESS_FILL = PatternFill(
    fill_type="solid",
    start_color="C6EFCE",
    end_color="C6EFCE",
)

ERROR_FILL = PatternFill(
    fill_type="solid",
    start_color="FFC7CE",
    end_color="FFC7CE",
)

def _autosize(ws):
    for col in ws.columns:
        length = max(len(str(c.value)) if c.value is not None else 0 for c in col)
        ws.column_dimensions[col[0].column_letter].width = min(length + 2, 50)

def _format_key(key):
    """
    Convert a primary key into a printable string.
    Supports both single and composite primary keys.
    """

    if isinstance(key, tuple):
        return " | ".join(map(str, key))

    return str(key)

def generate_report(
    result: ComparisonResult,
    old_file: str,
    new_file: str,
    primary_key: str,
    execution_time: float,
    numeric_tolerance: float | None,
    output_file: str = "reports/Comparison_Report.xlsx",
) -> str:
    wb = Workbook()

    ws = wb.active
    ws.title = "Dashboard"

    ws["A1"] = "BA TOOLKIT REPORT"
    ws["A1"].font = Font(size=16, bold=True)

    if result.validation_errors:

        status = "COMPARISON NOT PERFORMED"

        reason = result.validation_errors[0].category

        validation_count = len(result.validation_errors)

        modified = "N/A"
        new = "N/A"
        deleted = "N/A"
        matched = "N/A"
        cell_changes = "N/A"

        note = "Comparison stopped due to validation failure."

    else:

        status = "COMPARISON SUCCESSFUL"

        reason = "-"

        validation_count = 0

        modified = result.summary.modified_records
        new = result.summary.new_records
        deleted = result.summary.deleted_records
        matched = result.summary.matched_records
        cell_changes = result.summary.total_cell_changes

        note = "Comparison completed successfully."

    generated = datetime.now().strftime("%d-%b-%Y %I:%M:%S %p")

    dashboard_rows = [

        ("STATUS", status),
        ("Reason", reason),
        ("Validation Errors", validation_count),

        ("", ""),

        ("Old Workbook", old_file),
        
        ("New Workbook", new_file),
        ("Primary Key", primary_key),
        (
            "Numeric Tolerance",
            "Disabled"
            if numeric_tolerance is None
            else numeric_tolerance,
        ),
        ("Execution Time", f"{execution_time:.3f} sec"),
        ("Generated", generated),

        ("", ""),

        ("Modified Records", modified),
        ("New Records", new),
        ("Deleted Records", deleted),
        ("Matched Records", matched),
        ("Cell Changes", cell_changes),
        (
            "Matched by Tolerance",
            result.summary.matched_by_tolerance,
        ),

        ("", ""),

        ("Notes", note),
    ]

    row = 3

    for label, value in dashboard_rows:

        ws.cell(row=row, column=1).value = label
        ws.cell(row=row, column=2).value = value

        if label == "STATUS":

            ws.cell(row=row, column=2).font = Font(
            bold=True,
            size=13,
            )

        if status == "COMPARISON SUCCESSFUL":
            ws.cell(row=row, column=2).fill = SUCCESS_FILL
        else:
            ws.cell(row=row, column=2).fill = ERROR_FILL

        if label in (
            "STATUS",
            "Reason",
            "Validation Errors",
            "Old Workbook",
            "New Workbook",
            "Primary Key",
            "Execution Time",
            "Generated",
            "Modified Records",
            "New Records",
            "Deleted Records",
            "Matched Records",
            "Cell Changes",
            "Numeric Tolerance",
            "Matched by Tolerance",
            "Notes",
        ):
            ws.cell(row=row, column=1).font = Font(bold=True)

        row += 1

    _autosize(ws)

    if result.validation_errors:

    # -----------------------------
    # Validation Summary
    # -----------------------------

        ws2 = wb.create_sheet("Validation Summary")

        ws2.append(
            [
                "Category",
                "Workbook",
                "Count",
                "Details",
            ]
        )

        for error in result.validation_errors:

            if error.category == "Duplicate Primary Key":
                details = 'See "Duplicate Primary Keys" sheet'
            else:
                details = error.message

            ws2.append(
                [
                    error.category,
                    error.workbook,
                    error.count,
                    details,
                ]
            )

        _autosize(ws2)

    # -----------------------------
    # Validation Detail Sheets
    # -----------------------------

        for error in result.validation_errors:

            if error.category == "Duplicate Primary Key":
                ws_dup = wb.create_sheet("Duplicate Primary Keys")

                if error.details:

                    headers = list(error.details[0].keys())

                    ws_dup.append(headers)

                    for item in error.details:

                        ws_dup.append(
                        [item[h] for h in headers]
                    )

                _autosize(ws_dup)

    else:

        ws2 = wb.create_sheet("Modified Records")
        ws2.append(["Primary Key", "Column", "Old Value", "New Value"])
    
        for record in result.modified_records:
            for cell in record.changed_cells:
                ws2.append(
                    [
                        _format_key(record.key),
                        cell.column,
                        cell.old_value,
                        cell.new_value,
                    ]
                )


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
