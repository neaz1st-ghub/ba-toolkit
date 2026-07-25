# RELEASE NOTES

## BA Toolkit v0.2 Release Candidate 1 (RC1)

**Release Name:** Excel Comparison Foundation

---

# Overview

BA Toolkit v0.2 RC1 is the first release candidate of the Excel Comparison module.

This release is intended for **Internal User Acceptance Testing (UAT)** and focuses on delivering a reliable, audit-friendly Excel comparison solution for Business Analysts, Data Analysts, Banking Professionals, QA teams, and Operations users.

The primary objective of this release is to validate functionality, usability, and reporting quality through real-world business scenarios.

---

# Highlights

## Excel Comparison

* Compare two Excel workbooks using business keys.
* Support for both single and composite primary keys.
* Detect:

  * Modified records
  * New records
  * Deleted records
* Cell-level comparison with detailed reporting.
* Column-wise comparison statistics.

---

## Validation Framework

The application validates data before comparison.

Validation includes:

* Missing Primary Keys
* Blank Primary Keys
* Duplicate Primary Keys
* Column structure mismatch

If validation fails, the comparison is safely stopped and a validation report is generated.

---

## Reporting

Professional Excel reports include:

* Dashboard
* Modified Records
* New Records
* Deleted Records
* Column Statistics
* Validation Summary
* Duplicate Primary Keys

The Dashboard provides a concise overview of the comparison, including execution time, comparison status, summary statistics, and applied comparison options.

---

## Numeric Tolerance

This release introduces optional numeric tolerance.

When enabled:

* Numeric values within the specified tolerance are treated as matched.
* The Dashboard reports:

  * Numeric Tolerance
  * Matched by Tolerance

Exact comparison remains the default behavior.

---

# Intended Audience

This release is suitable for:

* Business Analysts
* Data Analysts
* Banking Professionals
* QA Engineers
* Operations Teams
* Data Migration Teams

---

# Known Limitations

Current limitations include:

* One worksheet comparison at a time
* Excel (.xlsx) files only
* Exact column structure required
* No column mapping
* No date normalization
* No batch comparison
* No PDF/HTML/JSON reports

Refer to **KNOWN_LIMITATIONS.md** for additional information.

---

# User Acceptance Testing

This release is provided for Internal User Acceptance Testing (UAT).

Testers are encouraged to:

* Execute the scenarios described in **UAT_CHECKLIST.md**
* Verify comparison accuracy using their own business datasets
* Review generated reports
* Record usability feedback
* Report defects and enhancement suggestions

User feedback collected during UAT will guide future development priorities.

---

# Documentation Included

The release package includes:

* README.md
* USER_GUIDE.md
* CHANGELOG.md
* ROADMAP.md
* KNOWN_LIMITATIONS.md
* UAT_CHECKLIST.md

---

# Future Direction

Planned enhancements include:

* Multiple worksheet comparison
* Entire workbook comparison
* Date normalization
* Column mapping
* Desktop GUI
* Batch processing
* Additional report formats
* Standalone installer

Development priorities may be adjusted based on UAT feedback.

---

# Acknowledgements

Thank you to everyone participating in the User Acceptance Testing process.

Your feedback is essential in helping improve BA Toolkit and ensuring it meets real-world business needs.

---

**Product:** BA Toolkit

**Module:** Excel Comparison

**Version:** v0.2 Release Candidate 1

**Release Status:** Internal UAT


# BA Toolkit
## Release Notes

Version: 0.2 RC2

Release Date: July 2026

---

## Overview

This release introduces Column Mapping, making it possible to compare Excel workbooks even when column names differ between files.

Users can now rename columns during comparison, ignore unnecessary columns, and receive detailed validation messages before comparison begins.

This significantly reduces manual preparation of source files and improves usability for real-world business analysis.

---

## New Features

### Column Mapping

A mapping workbook can now be supplied before comparison.

The mapping workbook allows users to:

- Rename columns from OLD to NEW
- Ignore unwanted columns
- Compare workbooks with different column names
- Reduce manual editing of source files

---

### Ignore Columns

Columns marked with Ignore = Y are excluded from comparison.

This allows users to ignore audit fields, timestamps, calculated fields, or any columns that are not relevant.

---

### Mapping Validation

The application validates the mapping workbook before comparison.

Validation includes:

- Required worksheet
- Required columns
- Invalid Ignore values
- Blank mappings
- Duplicate mappings
- Primary Key protection
- Missing workbook columns

---

### Improved Validation Messages

Instead of generic errors, the application now reports detailed validation information.

Example:
Mapping validation failed.

Missing NEW mappings:

• BALANCE
• RATE
• ODLIMIT


This allows users to correct all issues in a single edit.

---

## Improvements

- Cleaner progress messages
- Better comparison workflow
- Improved error reporting
- Optional Column Mapping support
- Warning suppression for harmless Excel header/footer messages
- Output folder automatically created beside the executable

---

## Compatibility

This version is fully backward compatible.

Users who do not require Column Mapping can continue using BA Toolkit exactly as before.

---

## Known Limitations

Current version supports:

- First worksheet only
- Excel (.xlsx) files only

Future versions will include:

- Multiple worksheet selection
- Enhanced comparison options
- GUI interface
- Standalone Column Rename utility

---

## Thank You

Thank you to everyone participating in User Acceptance Testing (UAT).

Your feedback helps improve BA Toolkit for future releases.