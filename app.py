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

def get_primary_key():
    """
    Prompt until a non-empty primary key is entered.
    """

    while True:

        key = input("Primary Key : ").strip()

        if key:
            return key

        print()
        print("Primary Key cannot be blank.")
        print("Please enter a valid column name.")
        print()

def compare_excel():

    print("\nExcel Comparison")
    print("----------------")

    old_file = input("Old workbook : ").strip()

    new_file = input("New workbook : ").strip()

    primary_key = get_primary_key()

    try:
        start_time = time.perf_counter()
        
        print("\nReading workbooks...")

        old_df = read_excel_file(old_file)

        new_df = read_excel_file(new_file)

        print("Comparing...")

        result = compare_dataframes(
            old_df,
            new_df,
            primary_key,
        )

        execution_time = time.perf_counter() - start_time


        print("Generating report...")
        report = generate_report(
            result=result,
            old_file=Path(old_file).name,
            new_file=Path(new_file).name,
            primary_key=primary_key,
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