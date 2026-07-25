# USER GUIDE

# BA Toolkit

## Version 0.2 Release Candidate 1

---

# Introduction

BA Toolkit is a desktop application designed to help Business Analysts, Data Analysts, Banking Professionals, QA teams, and Operations users compare Excel datasets quickly and accurately.

The current release includes the **Excel Comparison** module, which identifies differences between two Excel workbooks and generates a professional comparison report.

---

# System Requirements

* Microsoft Windows
* Microsoft Excel (.xlsx files)
* BA Toolkit application

No programming knowledge is required.

---

# Before You Begin

Ensure that:

* Both workbooks are in **.xlsx** format.
* The worksheet to be compared exists in both workbooks.
* The selected Primary Key uniquely identifies each record.
* The workbook does not contain duplicate Primary Keys.
* Both worksheets have matching column structures.

---

# Starting BA Toolkit

1. Double-click **BAToolkit.exe**.
2. The main menu will appear.
3. Select **Compare Excel Files**.

---

# Running a Comparison

The application will request the following information.

## Old Workbook

Select the original Excel workbook.

Example:

```
Customer_Old.xlsx
```

---

## New Workbook

Select the updated Excel workbook.

Example:

```
Customer_New.xlsx
```

---

## Primary Key(s)

Enter one or more columns that uniquely identify each record.

Single Primary Key:

```
ACCNO
```

Composite Primary Key:

```
BRANCH,ACCNO
```

Multiple Primary Keys must be separated by commas.

---

## Numeric Tolerance (Optional)

Numeric tolerance allows small numeric differences to be treated as matched.

Example:

```
0.01
```

This means that values differing by **0.01 or less** will not be reported as changes.

Leave the field blank to perform an exact comparison.

---

# Generated Report

After the comparison completes, BA Toolkit automatically generates an Excel report.

---

# Dashboard

The Dashboard provides a summary of the comparison, including:

* Comparison Status
* Old Workbook
* New Workbook
* Primary Key(s)
* Numeric Tolerance
* Execution Time
* Generated Date and Time
* Modified Records
* New Records
* Deleted Records
* Matched Records
* Cell Changes
* Matched by Tolerance
* Notes

---

# Modified Records

Displays every changed cell, including:

* Primary Key
* Column Name
* Old Value
* New Value

---

# New Records

Lists records that exist only in the new workbook.

---

# Deleted Records

Lists records that exist only in the old workbook.

---

# Column Statistics

Displays comparison statistics for every column.

Information includes:

* Column Name
* Matched Values
* Mismatched Values
* Match Percentage

---

# Validation Summary

If validation fails, this worksheet explains why the comparison could not be performed.

Examples include:

* Missing Primary Key
* Duplicate Primary Key
* Blank Primary Key
* Column Structure Mismatch

---

# Duplicate Primary Keys

When duplicate business keys are detected, this worksheet lists:

* Workbook
* Worksheet
* Business Key
* Occurrences
* Excel Row Numbers

This helps users quickly locate and correct duplicate records.

---

# Understanding Comparison Status

## Comparison Successful

The workbooks passed validation and were compared successfully.

---

## Comparison Not Performed

The comparison was stopped because one or more validation errors were detected.

Review the **Validation Summary** worksheet before attempting another comparison.

---

# Best Practices

For best results:

* Use stable business keys whenever possible.
* Ensure that both workbooks contain identical column structures.
* Remove duplicate Primary Keys before comparison.
* Review validation errors before relying on comparison results.
* Use Numeric Tolerance only when small rounding differences are acceptable.
* Keep the original workbooks unchanged for audit purposes.

---

# Frequently Asked Questions

## Can I compare multiple worksheets?

Not in the current release.

---

## Can I compare an entire workbook?

This feature is planned for a future release.

---

## Can I compare CSV files?

Not in the current release.

---

## Why did the comparison stop?

BA Toolkit stops the comparison whenever validation errors are detected.

Examples include:

* Missing Primary Key
* Duplicate Primary Key
* Blank Primary Key
* Column mismatch

Correct the validation issues and run the comparison again.

---

## Why are some numeric differences not reported?

If Numeric Tolerance is enabled, differences within the specified tolerance are treated as matched.

---

# Known Limitations

Current release supports:

* One worksheet comparison at a time
* Excel (.xlsx) workbooks only
* Exact column structure matching

Additional capabilities are planned for future releases.

---

# Version Information

BA Toolkit

Version: **0.2 Release Candidate 1**

Excel Comparison Module

---

# Feedback

User feedback is an important part of the BA Toolkit development process.

Suggestions, enhancement requests, and defect reports are encouraged and will be considered for future releases.


# BA Toolkit
## User Guide

Version 0.2 RC2

---

# 1. Overview

BA Toolkit is a desktop utility designed to compare Excel workbooks.

The application identifies:

- New records
- Deleted records
- Modified records
- Unchanged records

A detailed Excel report is generated after each comparison.

---

# 2. Requirements

Supported file type:

- Excel Workbook (.xlsx)

---

# 3. Running the Program

Launch the application.

Main Menu

1. Compare Excel Files

Select option: 1

---

# 4. Comparing Excel Files

The application asks for:

- OLD workbook
- NEW workbook
- Primary Key(s)
- Numeric Tolerance (optional)

Example
Old workbook :
New workbook :
Primary Key(s) :
Numeric Tolerance :


Numeric Tolerance can be left blank to disable.

---

# 5. Multiple Primary Keys

Multiple primary keys are supported.

Separate each key with a comma.

Example
ACCNO, LOAN_REF

The combined values must uniquely identify each record.

---

# 6. Column Mapping

Column Mapping is optional.

If no mapping workbook is supplied, BA Toolkit compares columns exactly as they appear in both workbooks.

If a mapping workbook is supplied, columns can be renamed before comparison.

This allows workbooks with different column names to be compared without modifying the source files.

---

# 7. Mapping Workbook Format

Worksheet name
Mappings


Required columns

| OLD | NEW | Ignore |
|-----|-----|--------|

Example

| OLD | NEW | Ignore |
|-----|-----|--------|
| ACCNO | ACCOUNT_NO | N |
| BALANCE | PRINCIPAL | N |
| COMMENTS | | Y |

Rules

- Ignore accepts only Y or N
- Ignore = Y excludes the column
- Ignore = N requires a NEW column
- Primary Key columns cannot be ignored

---

# 8. Validation

Before comparison begins, BA Toolkit validates:

- Workbook structure
- Mapping workbook
- Primary Keys
- Duplicate mappings
- Missing mappings
- Missing workbook columns

If validation fails, comparison is not performed.

The application reports all detected issues together.

---

# 9. Comparison Report

After a successful comparison, an Excel report is generated.

The report includes:

- Summary
- New Records
- Deleted Records
- Modified Records
- Unchanged Records

---

# 10. Reports Folder

The Reports folder is automatically created.

When using Python:
project\reports

When using the executable:
Same folder as BA Toolkit.exe


---

# 11. Tips

- Ensure Primary Keys uniquely identify each record.
- Use Column Mapping when workbook column names differ.
- Ignore columns that are not relevant to comparison.
- Use Numeric Tolerance when comparing calculated values.

---

# 12. Troubleshooting

### Mapping validation failed

Review the Mapping workbook for:

- Blank mappings
- Duplicate mappings
- Incorrect column names
- Invalid Ignore values

---

### Comparison was not performed

Check:

- Primary Keys
- Workbook structure
- Mapping configuration

Correct the reported issues and run the comparison again.

---

# 13. Current Limitations

Current release supports:

- First worksheet only
- Excel (.xlsx) files

Additional capabilities will be added in future releases.

---

Thank you for using BA Toolkit.