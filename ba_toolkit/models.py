"""
BA Toolkit
Version: 0.2 RC1

Report generation module.
Data Models

This module defines the data structures used throughout the application.

Why use dataclasses?

Instead of passing around dictionaries and lists, we define clear,
strongly-typed objects that represent our business data.

This improves:
- Readability
- Maintainability
- IDE auto-completion
- Type checking
"""

from dataclasses import dataclass, field
from typing import Any


# ==========================================================
# Summary Information
# ==========================================================

@dataclass
class Summary:
    """
    Overall comparison statistics.
    """

    total_old_records: int = 0
    total_new_records: int = 0

    matched_records: int = 0
    modified_records: int = 0

    new_records: int = 0
    deleted_records: int = 0

    total_cell_changes: int = 0

    matched_by_tolerance: int = 0


# ==========================================================
# Modified Cell
# ==========================================================

@dataclass
class ModifiedCell:
    """
    Represents one changed cell.

    Example

    Customer_ID : 1001
    Column      : Limit
    Old Value   : 50000
    New Value   : 55000
    """

    key: Any
    column: str

    old_value: Any
    new_value: Any


# ==========================================================
# Column Statistics
# ==========================================================

@dataclass
class ColumnStatistic:
    """
    Statistics for one column.
    """

    column_name: str

    matched: int = 0
    mismatched: int = 0

    match_percentage: float = 0.0


# ==========================================================
# Validation Error
# ==========================================================

@dataclass
class ValidationError:
    """
    Stores the result of a validation check.

    A validation may optionally include:
    - workbook name (OLD / NEW / BOTH)
    - number of affected records
    - detailed values (duplicate keys, missing columns, etc.)
    """

    category: str
    message: str

    workbook: str = ""

    count: int = 0

    details: list[Any] = field(default_factory=list)
# ==========================================================
# Modified Record
# ==========================================================
@dataclass
class ComparisonOptions:
    """
    User-selected comparison options.

    This dataclass centralizes all comparison settings so that
    the comparison engine remains independent of the UI.
    """

    primary_keys: list[str]

    numeric_tolerance: float | None = None

    mapping_file: str | None = None

    ignore_case: bool = False

    ignore_spaces: bool = False

    normalize_dates: bool = False

    ignored_columns: list[str] = field(default_factory=list)

    column_mapping_file: str | None = None
    
@dataclass
class ModifiedRecord:
    """
    Represents one modified business record.

    A modified record may contain one or many changed cells.
    """

    key: Any

    changed_cells: list[ModifiedCell] = field(default_factory=list)
# ==========================================================
# Comparison Result
# ==========================================================

@dataclass
class ComparisonResult:
    """
    Master object returned by the comparison engine.

    Every module receives this object instead of multiple
    dictionaries and lists.
    """

    summary: Summary = field(default_factory=Summary)

    modified_records: list[ModifiedRecord] = field(default_factory=list)

    new_records: list[dict] = field(default_factory=list)

    deleted_records: list[dict] = field(default_factory=list)

    column_statistics: list[ColumnStatistic] = field(default_factory=list)

    validation_errors: list[ValidationError] = field(default_factory=list)

@dataclass
class ColumnMapping:
    """
    Maps one OLD workbook column
    to one NEW workbook column.
    """

    old_column: str
    new_column: str
    ignore: bool = False

@dataclass
class MappingConfiguration:
    """
    Stores all column mappings
    used for one comparison.
    """

    mappings: list[ColumnMapping]

