# KNOWN LIMITATIONS

## BA Toolkit

### Version 0.2 Release Candidate 1

---

## Purpose

This document describes the current limitations of BA Toolkit Version 0.2 RC1.

These limitations are known and documented to ensure users understand the current scope of the application.

Many of these items are already planned for future releases.

---

# Current Limitations

## Worksheet Comparison

* The current version compares one worksheet at a time.
* Multiple worksheet comparison is not yet supported.
* Entire workbook comparison is not yet supported.

---

## Supported File Format

Currently supported:

* Microsoft Excel (.xlsx)

Not currently supported:

* .xls
* .csv
* .txt
* Database tables

---

## Column Structure

The compared worksheets must have matching column structures.

The application currently requires:

* Same column names
* Same column sequence

Column mapping is not yet available.

---

## Date Comparison

Dates are compared exactly as stored in Excel.

Different date formats representing the same date may be reported as differences.

Example:

```text
01-Jan-2026
2026-01-01
01/01/2026
```

Automatic date normalization is planned for a future release.

---

## Text Comparison

The comparison is currently strict.

Examples considered different:

```text
ABC
abc
```

```text
ABC
ABC␠
```

Optional case-insensitive and whitespace-insensitive comparison are planned for future releases.

---

## Numeric Comparison

Numeric tolerance is available but applies only to numeric values.

All non-numeric values are compared exactly.

---

## Report Formats

Current report format:

* Microsoft Excel (.xlsx)

Future releases may include:

* PDF
* HTML
* CSV
* JSON

---

## User Interface

The current release provides a simple menu-driven desktop application.

A graphical user interface (GUI) is planned for a future release.

---

## Configuration

Comparison settings are entered each time the application is run.

Saved comparison profiles and configuration files are not yet available.

---

## Batch Processing

The current version compares one workbook pair at a time.

Batch comparison and scheduled execution are planned for future releases.

---

## Performance

Performance depends on:

* Workbook size
* Number of records
* Number of columns
* Computer hardware

Typical business datasets are processed efficiently, but very large workbooks may require additional processing time.

---

## Future Enhancements

Planned enhancements include:

* Multiple worksheet comparison
* Entire workbook comparison
* Date normalization
* Column mapping
* Ignore selected columns
* Comparison profiles
* Batch processing
* CSV comparison
* PDF reports
* HTML reports
* JSON reports
* Protected PDF
* Digitally signed PDF
* Desktop GUI
* Standalone installer

---

## Continuous Improvement

BA Toolkit is under active development.

User feedback collected during User Acceptance Testing (UAT) will help prioritize future enhancements and improve the overall product.
