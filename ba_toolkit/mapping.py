"""
Column Mapping Module

Responsible for loading and validating
column mapping configuration files.
"""

from pathlib import Path
import pandas as pd
from collections import Counter
from ba_toolkit.models import (
    ColumnMapping,
    MappingConfiguration,
)


def load_mapping_configuration(
    mapping_file: str,
) -> MappingConfiguration:
    """
    Load a column mapping workbook.

    Implementation added in later commits.
    """

    path = Path(mapping_file)

    if not path.exists():
        raise FileNotFoundError(
            f"Mapping workbook not found: {mapping_file}"
        )

    df = pd.read_excel(
        path,
        sheet_name="Mappings",
    )
    required_columns = {
        "OLD",
        "NEW",
        "Ignore",
    }

    actual_columns = set(df.columns)

    missing_columns = required_columns - actual_columns

    if missing_columns:
        raise ValueError(
            "Mapping worksheet is missing required column(s): "
            + ", ".join(sorted(missing_columns))
        )

    mappings = []

    for _, row in df.iterrows():

        old_value = (
            ""
            if pd.isna(row["OLD"])
            else str(row["OLD"]).strip()
        )

        new_value = (
            ""
            if pd.isna(row["NEW"])
            else str(row["NEW"]).strip()
        )

        ignore_value = (
            ""
            if pd.isna(row["Ignore"])
            else str(row["Ignore"]).strip().upper()
        )

        if ignore_value not in {"Y", "N"}:
            raise ValueError(
                f"Invalid Ignore value '{ignore_value}' "
                "found in mapping workbook. "
                "Allowed values are Y or N."
            )

        mappings.append(
            ColumnMapping(
                old_column=old_value,
                new_column=new_value,
                ignore=ignore_value == "Y",
            )
        )

    return MappingConfiguration(
        mappings=mappings
    )

def add_validation_error(
    errors: list[str],
    title: str,
    items: list[str],
) -> None:
    """
    Add a formatted validation section.
    """

    if not items:
        return

    errors.append(
        f"{title}:\n"
        + "\n".join(
            f"• {item}"
            for item in items
        )
    )

def validate_mapping_configuration(
    config: MappingConfiguration,
) -> None:
    """
    Validate a mapping configuration.

    Raises
    ------
    ValueError
        If the mapping configuration is invalid.
    """

    if not config.mappings:
        raise ValueError(
            "Mapping workbook contains no mappings."
        )

    errors = []

    # -------------------------------------------------
    # Blank OLD column names
    # -------------------------------------------------

    blank_old = [
        index + 2
        for index, mapping in enumerate(config.mappings)
        if not mapping.old_column
    ]

    add_validation_error(
        errors,
        "Blank OLD column name(s)",
        [f"Row {row}" for row in blank_old],
    )

    # -------------------------------------------------
    # Missing NEW mappings
    # -------------------------------------------------

    missing_new = [
        mapping.old_column
        for mapping in config.mappings
        if not mapping.ignore
        and not mapping.new_column
    ]

    add_validation_error(
        errors,
        "Missing NEW mappings",
        missing_new,
    )

    # -------------------------------------------------
    # Duplicate OLD mappings
    # -------------------------------------------------

    duplicate_old = [
        column
        for column, count in Counter(
            mapping.old_column
            for mapping in config.mappings
            if mapping.old_column
        ).items()
        if count > 1
    ]

    add_validation_error(
        errors,
        "Duplicate OLD mappings",
        duplicate_old,
    )

    # -------------------------------------------------
    # Duplicate NEW mappings
    # -------------------------------------------------

    duplicate_new = [
        column
        for column, count in Counter(
            mapping.new_column
            for mapping in config.mappings
            if mapping.new_column
        ).items()
        if count > 1
    ]

    add_validation_error(
        errors,
        "Duplicate NEW mappings",
        duplicate_new,
    )

    # -------------------------------------------------
    # Raise all validation errors together
    # -------------------------------------------------

    if errors:
        raise ValueError(
            "Mapping validation failed.\n\n"
            )

    # -------------------------------------------------
    # Raise all validation errors together
    # -------------------------------------------------

    if errors:
        raise ValueError(
            "Mapping validation failed.\n\n"
            + "\n\n".join(errors)
        )


def apply_column_mapping(
    df,
    config: MappingConfiguration,
):
    """
    Rename NEW workbook columns
    according to the mapping configuration.
    """

    rename_dict = {}

    for mapping in config.mappings:

        if mapping.ignore:
            continue

        rename_dict[mapping.new_column] = mapping.old_column
    """
    print("\nRename Dictionary:")
    print(rename_dict)
    print("\nNEW Workbook Columns:")
    print(list(df.columns))
    """    
    
    return df.rename(columns=rename_dict)


def remove_ignored_columns(
    df,
    config: MappingConfiguration,
    use_old_columns: bool,
):
    """
    Remove ignored columns from a DataFrame.
    """

    if use_old_columns:

        ignored_columns = [
            mapping.old_column
            for mapping in config.mappings
            if mapping.ignore
        ]

    else:

        ignored_columns = [
            mapping.new_column
            for mapping in config.mappings
            if mapping.ignore
        ]    

    return df.drop(
        columns=ignored_columns,
        errors="ignore",
    )


def validate_mapped_columns(
    old_df,
    new_df,
):
    """
    Validate that the effective column
    structures match after mapping.
    """

    old_columns = set(old_df.columns)
    new_columns = set(new_df.columns)

    missing_in_new = sorted(old_columns - new_columns)
    extra_in_new = sorted(new_columns - old_columns)

    if missing_in_new or extra_in_new:

        message = []

        if missing_in_new:
            message.append(
                "Missing columns in NEW workbook:\n"
                + ", ".join(missing_in_new)
            )

        if extra_in_new:
            message.append(
                "Unexpected columns in NEW workbook:\n"
                + ", ".join(extra_in_new)
            )

        raise ValueError(
            "\n\n".join(message)
        )

def validate_mapping_columns(
    config: MappingConfiguration,
    old_columns: set[str],
    new_columns: set[str],
) -> None:
    """
    Validate that mapped columns exist
    in the source workbooks.
    """

    errors = []

    missing_old = sorted(
        mapping.old_column
        for mapping in config.mappings
        if (
            not mapping.ignore
            and mapping.old_column
            and mapping.old_column not in old_columns
        )
    )

    if missing_old:
        errors.append(
            "OLD workbook does not contain:\n"
            + "\n".join(
                f"• {column}"
                for column in missing_old
            )
        )

    missing_new = sorted(
        mapping.new_column
        for mapping in config.mappings
        if (
            not mapping.ignore
            and mapping.new_column
            and mapping.new_column not in new_columns
        )
    )

    add_validation_error(
        errors,
        "Missing NEW mappings",
        missing_new,
    )

    if errors:
        raise ValueError(
            "Mapping column validation failed.\n\n"
            + "\n\n".join(errors)
        )