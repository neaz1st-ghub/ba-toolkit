BA Toolkit
Version
v0.2 Release Candidate 1
Overview
BA Toolkit is a desktop utility designed for Business Analysts, Data Analysts,
Banking Professionals, and QA teams to compare Excel datasets quickly,
accurately, and professionally.

The toolkit focuses on identifying business-level differences between two
datasets while producing clear, audit-friendly reports.

The first module included in BA Toolkit is Excel Comparison.
Additional tools will be added in future releases.
Features
✔ Single Primary Key comparison

✔ Composite Primary Keys

✔ Modified Record detection

✔ New Record detection

✔ Deleted Record detection

✔ Cell-level comparison

✔ Column Statistics

✔ Validation Summary

✔ Duplicate Primary Key reporting

✔ Numeric Tolerance (optional)

✔ Professional Excel reports

✔ Dynamic worksheet names

✔ Execution time reporting
Current Project Structure
BA Toolkit
│
├── app.py
├── ba_toolkit/
│   ├── compare.py
│   ├── excel.py
│   ├── report.py
│   └── models.py
│
├── reports/
├── samples/
├── tests/
└── README.md
Requirements
Python 3.11+

pandas

openpyxl
Installation
git clone <repository>

cd BA_Toolkit

pip install -r requirements.txt
Usage
python app.py

pip install colorama
python.exe -m pip install --upgrade pip

The application will prompt for:

Old Workbook

New Workbook

Primary Key(s)

Numeric Tolerance (optional)
Report Output

The generated Excel report contains:

Dashboard

Modified Records

New Records

Deleted Records

Column Statistics

Validation Summary

Duplicate Primary Keys

Depending on the comparison results.

Example
Old Workbook :
customer_old.xlsx

New Workbook :
customer_new.xlsx

Primary Key(s) :
ACCNO

Numeric Tolerance :
0.01
Current Limitations
Single worksheet comparison

Excel (.xlsx) only

Strict column matching

No GUI yet

No PDF/HTML export
Planned Enhancements
GUI/Desktop Application

Standalone EXE

Date normalization

Column Mapping

Workbook comparison

Multiple worksheet comparison

CSV support

PDF / HTML / JSON reports

Configuration Profiles

Batch Comparison
License
MIT License

(or whichever license you choose later)

Author
Neaz Mohammed Khan

Business Analyst
Banking & Data Reconciliation
Acknowledgements
Developed as part of a continuous software engineering journey
towards building practical Business Analyst productivity tools.

Built with Python, pandas and openpyxl.