
"""
BA Toolkit
Version: 0.2 RC1

Report generation module.

Core comparison engine.
"""

from dataclasses import asdict
from typing import Any
from numpy import rint
import pandas as pd
import numbers

from .models import (
    ComparisonResult,
    ComparisonOptions,
    ModifiedRecord,
    ModifiedCell,
    ColumnStatistic,
    ValidationError,
)


def compare_dataframes(
    old_df: pd.DataFrame,
    new_df: pd.DataFrame,
    options: ComparisonOptions,
    old_sheet: str,
    new_sheet: str,
) -> ComparisonResult:

    """
    Compare two DataFrames using a business key.
    """

    result = ComparisonResult()
    primary_keys = options.primary_keys
    tolerance = options.numeric_tolerance
    # ---------- Validation ----------
     
    for key in primary_keys:

        old_exists = key in old_df.columns
        new_exists = key in new_df.columns


    if not old_exists and not new_exists:
        result.validation_errors.append(
            ValidationError(
                category="Primary Key",
                workbook="BOTH",
                count=0,
                message=f"{key} not found in BOTH workbooks.",
                )
            )
            
        return result

    if not old_exists:
        result.validation_errors.append(
            ValidationError(
                category="Primary Key",
                workbook="OLD",
                count=0,
                message=f"{key} not found in OLD workbook.",
                )
            )
        return result

    if not new_exists:
        result.validation_errors.append(
            ValidationError(
                category="Primary Key",
                workbook="NEW",
                count=0,
                message=f"{key} not found in NEW workbook.",
                )
            )
        return result

    if list(old_df.columns) != list(new_df.columns):
        result.validation_errors.append(
            ValidationError(
                category="Columns",
                message="Column structures do not match.",
            )
        )
        return result

    if old_df[primary_keys].isna().any().any():
        result.validation_errors.append(
            ValidationError(
                category="Primary Key",
                workbook="OLD",
                message="Blank primary key(s) found in OLD workbook.",
            )
        )
        return result

    if new_df[primary_keys].isna().any().any():
        result.validation_errors.append(
            ValidationError(
                category="Primary Key",
                workbook="NEW",
                message="Blank primary key(s) found in NEW workbook.",
            )
        )
        return result

    if old_df.duplicated(subset=primary_keys).any():

        duplicates = old_df.loc[
            old_df.duplicated(subset=primary_keys, keep=False),
            primary_keys
        ]
        summary = []

        grouped = duplicates.groupby(primary_keys, sort=True)

        for key_values, group in grouped:

            if not isinstance(key_values, tuple):
                key_values = (key_values,)

            business_key = " | ".join(map(str, key_values))

            excel_rows = ", ".join(
                str(i + 2)
                for i in group.index
            )

            summary.append(
                {
                    "Workbook": "OLD",
                    "Worksheet": old_sheet,
                    "Business Key": business_key,
                    "Occurrences": len(group),
                    "Excel Rows": excel_rows,
                }
            )



        result.validation_errors.append(
            ValidationError(
                category="Duplicate Primary Key",
                workbook="OLD",
                count = len(duplicates.drop_duplicates()),
                message="Duplicate primary keys found.",
                details=summary,
            )
        )

        return result

    if new_df.duplicated(subset=primary_keys).any():

        duplicates = new_df.loc[
            new_df.duplicated(subset=primary_keys, keep=False),
        primary_keys
        ]

        summary = []

        grouped = duplicates.groupby(primary_keys, sort=True)

        for key_values, group in grouped:

            if not isinstance(key_values, tuple):
                key_values = (key_values,)

            business_key = " | ".join(map(str, key_values))

            excel_rows = ", ".join(
                str(i + 2)
                for i in group.index
            )

            summary.append(
                {
                    "Workbook": "NEW",
                    "Worksheet": new_sheet,
                    "Business Key": business_key,
                    "Occurrences": len(group),
                    "Excel Rows": excel_rows,
                }
            )

        result.validation_errors.append(
            ValidationError(
                category="Duplicate Primary Key",
                workbook="NEW",
                count = len(duplicates.drop_duplicates()),
                message="Duplicate primary keys found.",
                details=summary,
            )
        )

        return result

    result.summary.total_old_records = len(old_df)
    result.summary.total_new_records = len(new_df)

    old_index = old_df.set_index(primary_keys).to_dict("index")
    new_index = new_df.set_index(primary_keys).to_dict("index")

    old_keys = set(old_index.keys())
    new_keys = set(new_index.keys())

    common_keys = old_keys & new_keys
    new_only = new_keys - old_keys
    deleted_only = old_keys - new_keys

    for key in sorted(new_only):
        row = {}
        if len(primary_keys) == 1:
            row[primary_keys[0]] = key
        else:
            for column, value in zip(primary_keys, key):
                row[column] = value        
        row.update(new_index[key])
        result.new_records.append(row)

    for key in sorted(deleted_only):
        row = {}
        if len(primary_keys) == 1:
            row[primary_keys[0]] = key
        else:
            for column, value in zip(primary_keys, key):
                row[column] = value
        row.update(old_index[key])
        result.deleted_records.append(row)

    column_stats = {
        c: ColumnStatistic(column_name=c)
        for c in old_df.columns
        if c not in primary_keys
    }

    for key in sorted(common_keys):
        old_row = old_index[key]
        new_row = new_index[key]

        modified = ModifiedRecord(key=key)

        changed = False

        for column in old_df.columns:

            if column in primary_keys:
                continue

            old_value = old_row[column]
            new_value = new_row[column]

            if pd.isna(old_value) and pd.isna(new_value):
                column_stats[column].matched += 1
                continue

            if old_value != new_value:
                # Optional numeric tolerance
                if (
                    tolerance is not None
                    and isinstance(old_value, numbers.Number)
                    and isinstance(new_value, numbers.Number)
                    and abs(old_value - new_value) <= tolerance
                ):

                    column_stats[column].matched += 1
                    result.summary.matched_by_tolerance += 1

                else:

                    changed = True

                    modified.changed_cells.append(
                        ModifiedCell(
                            key=key,
                            column=column,
                            old_value=old_value,
                            new_value=new_value,
                        )
                    )
                    column_stats[column].mismatched += 1
                    result.summary.total_cell_changes += 1

            else:

                column_stats[column].matched += 1

        if changed:
            result.modified_records.append(modified)
        else:
            result.summary.matched_records += 1

    result.summary.modified_records = len(result.modified_records)
    result.summary.new_records = len(result.new_records)
    result.summary.deleted_records = len(result.deleted_records)

    for stat in column_stats.values():
        total = stat.matched + stat.mismatched
        if total:
            stat.match_percentage = round((stat.matched / total) * 100, 2)
        result.column_statistics.append(stat)

    return result
