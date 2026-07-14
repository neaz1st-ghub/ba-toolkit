"""
BA Toolkit
Application Entry Point

This file should remain as small as possible.
Its only responsibility is to start the application.
"""

"""
BA Toolkit

Release 0.1
"""
from pathlib import Path
import time

from ba_toolkit.compare import compare_dataframes
from ba_toolkit.excel import read_excel_file
from ba_toolkit.report import generate_report

def get_primary_keys():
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
            return primary_keys

        print()
        print("Invalid Primary Key.")
        print()

def compare_excel():

    print("\nExcel Comparison")
    print("----------------")

    old_file = input("Old workbook : ").strip()

    new_file = input("New workbook : ").strip()

    primary_keys = get_primary_keys()

    try:
        start_time = time.perf_counter()
        
        print("\nReading workbooks...")
        old_df, old_sheet = read_excel_file(old_file)
        new_df, new_sheet = read_excel_file(new_file)

        print("Comparing...")

        result = compare_dataframes(
            old_df,
            new_df,
            primary_keys,
            old_sheet,
            new_sheet,
        )

        execution_time = time.perf_counter() - start_time


        print("Generating report...")
        report = generate_report(
            result=result,
            old_file=Path(old_file).name,
            new_file=Path(new_file).name,
            primary_key=", ".join(primary_keys),
            execution_time=execution_time,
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