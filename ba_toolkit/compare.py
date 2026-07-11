
"""
BA Toolkit - compare.py
Version 0.1 (Skeleton)

Core comparison engine.
"""

from dataclasses import asdict
from typing import Any
import pandas as pd

from .models import (
    ComparisonResult,
    ModifiedRecord,
    ModifiedCell,
    ColumnStatistic,
    ValidationError,
)


def compare_dataframes(
    old_df: pd.DataFrame,
    new_df: pd.DataFrame,
    primary_key: str,
) -> ComparisonResult:
    """
    Compare two DataFrames using a business key.
    """

    result = ComparisonResult()

    # ---------- Validation ----------

# ---------- Validation ----------

    old_exists = primary_key in old_df.columns
    new_exists = primary_key in new_df.columns

    if not old_exists and not new_exists:
        result.validation_errors.append(
            ValidationError(
                category="Primary Key",
                message="Primary Key column not found in BOTH workbooks.",
        )
    )
        return result

    if not old_exists:
        result.validation_errors.append(
            ValidationError(
                category="Primary Key",
                message="Primary Key column not found in OLD workbook.",
        )
    )
        return result

    if not new_exists:
        result.validation_errors.append(
            ValidationError(
                category="Primary Key",
                message="Primary Key column not found in NEW workbook.",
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

    if old_df[primary_key].isna().any():
        result.validation_errors.append(
            ValidationError(
                category="Primary Key",
                message="Blank primary key(s) found in OLD workbook.",
            )
        )
        return result

    if new_df[primary_key].isna().any():
        result.validation_errors.append(
            ValidationError(
                category="Primary Key",
                message="Blank primary key(s) found in NEW workbook.",
            )
        )
        return result

    if old_df[primary_key].duplicated().any():
        result.validation_errors.append(
            ValidationError(
                category="Primary Key",
                message="Duplicate primary key(s) found in OLD workbook.",
            )
        )
        return result

    if new_df[primary_key].duplicated().any():
        result.validation_errors.append(
            ValidationError(
                category="Primary Key",
                message="Duplicate primary key(s) found in NEW workbook.",
            )
        )
        return result

    result.summary.total_old_records = len(old_df)
    result.summary.total_new_records = len(new_df)

    old_index = old_df.set_index(primary_key).to_dict("index")
    new_index = new_df.set_index(primary_key).to_dict("index")

    old_keys = set(old_index.keys())
    new_keys = set(new_index.keys())

    common_keys = old_keys & new_keys
    new_only = new_keys - old_keys
    deleted_only = old_keys - new_keys

    for key in sorted(new_only):
        row = {primary_key: key}
        row.update(new_index[key])
        result.new_records.append(row)

    for key in sorted(deleted_only):
        row = {primary_key: key}
        row.update(old_index[key])
        result.deleted_records.append(row)

    column_stats = {
        c: ColumnStatistic(column_name=c)
        for c in old_df.columns
        if c != primary_key
    }

    for key in sorted(common_keys):
        old_row = old_index[key]
        new_row = new_index[key]

        modified = ModifiedRecord(key=key)

        changed = False

        for column in old_df.columns:

            if column == primary_key:
                continue

            old_value = old_row[column]
            new_value = new_row[column]

            if pd.isna(old_value) and pd.isna(new_value):
                column_stats[column].matched += 1
                continue

            if old_value != new_value:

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
