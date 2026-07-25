"""
BA Toolkit
Application Entry Point

This file should remain as small as possible.
Its only responsibility is to start the application.
"""

"""
BA Toolkit
Version: 0.2 RC1

Report generation module.
"""
from pathlib import Path
import time

from ba_toolkit.compare import compare_dataframes
from ba_toolkit.excel import read_excel_file
from ba_toolkit.report import generate_report
from ba_toolkit.models import ComparisonOptions

import sys
from colorama import Fore, Style, init
init(autoreset=True)

from ba_toolkit.mapping import (
    load_mapping_configuration,
    validate_mapping_configuration,
    apply_column_mapping,
    remove_ignored_columns,
    validate_mapped_columns,
    validate_mapping_columns,
)

def get_output_folder():
    """
    Return the reports folder.

    When running from source:
        ProjectFolder/reports

    When running as EXE:
        EXEFolder/reports
    """

    if getattr(sys, "frozen", False):
        base_path = Path(sys.executable).parent
    else:
        base_path = Path(__file__).parent

    return base_path / "reports"

def get_comparison_options():
    """
    Prompt until at least one primary key is entered.

    Users may enter:

    ACCNO

    or

    BRANCH,ACCNO

    or

    BRANCH,ACCNO,CURRENCY
    """

    while True:

        keys = input("Primary Key(s) : ").strip()

        if not keys:
            print()
            print("At least one Primary Key is required.")
            print()
            continue

        primary_keys = [
            key.strip()
            for key in keys.split(",")
            if key.strip()
        ]

        if primary_keys:
            numeric_tolerance = get_numeric_tolerance()

            use_mapping = (
                input(
                    "Use Column Mapping? (Y/N): "
                )
                .strip()
                .upper()
            )

            mapping_file = None

            if use_mapping == "Y":

                mapping_file = input(
                    "Mapping workbook : "
                ).strip()

            return ComparisonOptions(
                primary_keys=primary_keys,
                numeric_tolerance=numeric_tolerance,
                mapping_file=mapping_file,
            )



        print()
        print("Invalid Primary Key.")
        print()

        

def get_numeric_tolerance() -> float | None:
    """
    Prompt for an optional numeric tolerance.

    Returns
    -------
    float | None
    """

    while True:

        value = input(
            "Numeric Tolerance (optional, press Enter to disable): "
        ).strip()

        if value == "":
            return None

        try:

            tolerance = float(value)

            if tolerance < 0:

                print()
                print("Tolerance cannot be negative.")
                print()

                continue

            return tolerance

        except ValueError:

            print()
            print("Invalid numeric value.")
            print()


def compare_excel():

    print("\nExcel Comparison")
    print("----------------")

    old_file = input("Old workbook : ").strip()

    new_file = input("New workbook : ").strip()

    options = get_comparison_options()

    print()
    print("Comparison Settings")
    print("-------------------")
    print(f"Primary Key(s)      : {', '.join(options.primary_keys)}")

    if options.numeric_tolerance is None:
        print("Numeric Tolerance   : Disabled")
    else:
        print(f"Numeric Tolerance   : ±{options.numeric_tolerance}")

    try:
        start_time = time.perf_counter()
        
        print("\nReading workbooks...")
        old_df, old_sheet = read_excel_file(old_file)
        new_df, new_sheet = read_excel_file(new_file)
        old_columns = set(old_df.columns)
        new_columns = set(new_df.columns)
        print(Fore.GREEN + "✓ Workbooks loaded successfully.")

        mapping_config = None

        if options.mapping_file:

            print("Loading column mapping...")

            mapping_config = load_mapping_configuration(
                options.mapping_file
            )

            validate_mapping_configuration(
                mapping_config
            )

            validate_mapping_columns(
                mapping_config,
                old_columns,
                new_columns,
            )

            ignored_columns = {
                mapping.old_column
                for mapping in mapping_config.mappings
                if mapping.ignore
            }

            ignored_primary_keys = [
                key
                for key in options.primary_keys
                if key in ignored_columns
            ]

            if ignored_primary_keys:

                raise ValueError(
                    "Primary key(s) cannot be ignored: "
                    + ", ".join(ignored_primary_keys)
                )

            new_df = apply_column_mapping(
                new_df,
                mapping_config,
            )

            old_df = remove_ignored_columns(
                old_df,
                mapping_config,
                use_old_columns=True,
            )

            new_df = remove_ignored_columns(
                new_df,
                mapping_config,
                use_old_columns=False,
            )

            validate_mapped_columns(
                old_df,
                new_df,
            )

            print("\nOLD Columns:")
            print(list(old_df.columns))
            print("\nNEW Columns:")
            print(list(new_df.columns))
            print(Fore.GREEN + "✓ Column mapping applied successfully.")

        print("\nComparing data...")

        result = compare_dataframes(
            old_df,
            new_df,
            options,
            old_sheet,
            new_sheet,
        )

        if result.validation_errors:

            print(Fore.YELLOW + "⚠ Validation failed.")
            print(Fore.YELLOW + "Comparison was not performed.")

        else:

            print(Fore.GREEN + "✓ Comparison completed successfully.")

        execution_time = time.perf_counter() - start_time


        print("\nGenerating report...")

        output_folder = get_output_folder()

        output_file = output_folder / "Comparison_Report.xlsx"

        report = generate_report(
            result=result,
            old_file=Path(old_file).name,
            new_file=Path(new_file).name,
            primary_key=", ".join(options.primary_keys),
            execution_time=execution_time,
            numeric_tolerance=options.numeric_tolerance,
            output_file=str(output_file),
        )

        print(Fore.GREEN + "✓ Report generated successfully.")

        print()

        print(f"Report saved to:\n{report}")

        print(f"\nExecution Time : {execution_time:.3f} seconds")

    except FileNotFoundError as e:

        print()
        print(Fore.RED + "ERROR")
        print()
        print(e)
        print()
        print("Please verify the file path and try again.")

    except Exception as e:

        print()
        print(Fore.RED + "ERROR")
        print()
        print(e)


def main():

    while True:

        print()

        print("=" * 50)
        print("BA TOOLKIT")
        print("=" * 50)

        print("1. Compare Excel Files")
        print("0. Exit")

        choice = input("\nSelect option : ").strip()

        if choice == "1":

            compare_excel()

        elif choice == "0":

            print("\nGoodbye.")

            break

        else:

            print("\nInvalid option.")


if __name__ == "__main__":
    main()