"""
BA Toolkit
Main Menu

This module is responsible for:

- Displaying the application title
- Showing the menu
- Receiving user input
- Routing the user to the selected module

No business logic should be written here.
"""


# ==========================================================
# Display Application Header
# ==========================================================
from copy import error
from random import choice

from ba_toolkit.excel import read_excel, workbook_info
def display_header():
    """Display the application banner."""

    print()
    print("=" * 50)
    print("           BA TOOLKIT")
    print(" Business Analyst Productivity Toolkit")
    print("=" * 50)


# ==========================================================
# Display Main Menu
# ==========================================================

def display_menu():
    """Display the main application menu."""

    print()
    print("1. Excel Compare")
    print("2. Exit")
    print()


# ==========================================================
# Handle Menu Selection
# ==========================================================

def handle_selection(choice):
    """
    Process the user's menu selection.

    Parameters
    ----------
    choice : str
        Menu option entered by the user.
    """

    if choice == "1":

        print()

        old_file = input("Old Excel File : ")

        new_file = input("New Excel File : ")

        key_column = input("Primary Key : ")

        print("\nReading workbooks...\n")

        try:

            old_df = read_excel(old_file)

            new_df = read_excel(new_file)

            workbook_info(old_df, "Old Workbook")

            workbook_info(new_df, "New Workbook")

            print(f"\nPrimary Key : {key_column}")

        except Exception as error:

            print()

            print(error)

        input("\nPress Enter to continue...")

    elif choice == "2":
        print("\nThank you for using BA Toolkit.")
        return False

    else:
        print("\nInvalid selection.")
        input("Press Enter to continue...")

    return True


# ==========================================================
# Main Application Loop
# ==========================================================

def main():
    """
    Main application loop.

    This function controls the application's lifecycle.
    """

    running = True

    while running:

        display_header()

        display_menu()

        choice = input("Select an option: ")

        running = handle_selection(choice)