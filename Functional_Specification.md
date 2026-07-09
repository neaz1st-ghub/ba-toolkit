BA Toolkit - Functional Specification

Document Version: 0.1

Module: Excel Data Comparison & Validation Engine

Status: Draft

1. Purpose
Objective

Develop a professional Excel comparison tool that enables Business Analysts to validate data between two Excel workbooks quickly, accurately, and with minimal manual effort.

The tool is intended to replace manual Excel comparisons, reduce human error, and generate professional reports suitable for UAT, system migration, data reconciliation, regulatory reporting validation, and production verification.

2. Target Users

Primary users

Business Analysts
System Analysts
Banking Professionals
Data Migration Teams
UAT Teams
Operations Teams

Secondary users

Developers
Test Engineers
Auditors
Data Analysts
3. Business Problems

The tool should eliminate tasks such as:

✓ VLOOKUP comparisons

✓ XLOOKUP comparisons

✓ INDEX/MATCH comparisons

✓ Manual filtering

✓ Manual highlighting

✓ Manual row-by-row verification

✓ Manual data reconciliation

4. Supported Files

Version 1

Excel (.xlsx)

Future

CSV
XLS
XML
Database Tables
SQL Query Result
API Response
5. Inputs

Mandatory

Old Workbook

New Workbook

Primary Key Column

Example

Customer_ID

Optional

Worksheet Name

Header Row

Ignore Blank Rows

Case Sensitive

Trim Spaces

Treat NULL as Blank

Ignore Column Order

Compare Formulas

Compare Formatting

6. Comparison Levels

This is where I want to expand your original idea.

Instead of one comparison,

we'll support multiple levels.

Level 1

Workbook Validation

Questions answered

Workbook exists?
Sheet names match?
Number of sheets?
Hidden sheets?
Duplicate sheet names?
Level 2

Worksheet Validation

Questions answered

Same columns?
Missing columns?
Additional columns?
Column order?
Data type mismatch?

Example

Old

Customer_ID
Limit
Branch

New

Customer_ID
Branch
Limit

User can decide

Ignore order?

YES / NO

Level 3

Record Comparison

Results

New Records

Deleted Records

Matched Records

Duplicate Keys

Missing Keys

Level 4

Cell Comparison

Exactly as you suggested.

Every matching key

↓

Every column

↓

Every value

Example

Key	Column	Old	New
1001	Limit	50000	75000
Level 5

Formula Comparison

Optional

Compare

=SUM(A1:A10)

vs

=SUM(A1:A9)
Level 6

Formatting Comparison

Optional

Compare

Font
Fill
Border
Number Format

Useful for templates.

7. Reports

I think we need several sheets.

Sheet 1

Dashboard

Workbook Comparison

Old Rows

New Rows

New Records

Deleted Records

Modified Records

Matched Records

Execution Time
Sheet 2

Column Summary

Exactly your suggestion.

Column	Match	Mismatch	% Match
Limit	25150	268	98.94

Excellent KPI.

Sheet 3

Modified Cells

|Key|Column|Old|New|

Only changed values.

Sheet 4

New Records

Entire rows.

Sheet 5

Deleted Records

Entire rows.

Sheet 6

Duplicate Keys

If any.

Sheet 7

Validation Errors

Missing key

Null key

Duplicate key

Missing column

8. Highlight Workbook

One of your best ideas.

Instead of producing only reports,

generate a copy of the New Workbook.

Highlight changed cells.

Example

Customer_ID	Limit	Status
1001	🟨75000	Active

Possible color standard

🟨 Yellow

Changed value

🟩 Green

New row

🟥 Red

Deleted (report only)

🟦 Blue

Validation warning

We'll make colors configurable later.

9. Summary Statistics

Instead of only

Modified Records = 54

We'll provide

Column Name

Total Compared

Matched

Changed

Match %

Mismatch %

Exactly as you requested.

This will be one of the most valuable outputs.

10. Performance

Target

100,000 rows

200 columns

Completion

Less than 30 seconds

Memory efficient.

11. User Experience

CLI initially.

Future

Desktop GUI.

Business logic remains unchanged.

12. Out of Scope (Version 1)

To keep the first release focused, we will not include:

Pivot table comparison
VBA macro comparison
Chart comparison
Embedded objects
Password-protected workbook handling
Cloud storage integration
13. Future Enhancements

Some ideas for Version 2 and beyond:

Compare Excel with database tables
Compare two SQL query results
Scheduled comparisons
PDF summary reports
Email report distribution
Configuration profiles
Command-line batch processing
REST API for automation