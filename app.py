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
            return ComparisonOptions(
                primary_keys=primary_keys,
                numeric_tolerance=numeric_tolerance,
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

    try:
        start_time = time.perf_counter()
        
        print("\nReading workbooks...")
        old_df, old_sheet = read_excel_file(old_file)
        new_df, new_sheet = read_excel_file(new_file)

        print("Comparing...")

        result = compare_dataframes(
            old_df,
            new_df,
            options,
            old_sheet,
            new_sheet,
        )

        execution_time = time.perf_counter() - start_time


        print("Generating report...")

        report = generate_report(
            result=result,
            old_file=Path(old_file).name,
            new_file=Path(new_file).name,
            primary_key=", ".join(options.primary_keys),
            execution_time=execution_time,
            numeric_tolerance=options.numeric_tolerance,
        )


        print("\nComparison completed.")

        print(f"Report saved to:\n{report}")
        print(f"\nExecution Time : {execution_time:.3f} seconds")
    except Exception as e:

        print()

        print("ERROR")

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