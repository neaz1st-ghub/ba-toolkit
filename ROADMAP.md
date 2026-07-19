# ROADMAP

## BA Toolkit Product Roadmap

This roadmap outlines the planned evolution of BA Toolkit.

The priorities may change based on user feedback collected during User Acceptance Testing (UAT).

---

# Vision

BA Toolkit aims to become a lightweight desktop productivity suite for Business Analysts, Data Analysts, Banking Professionals, QA teams, and Operations users.

The goal is to automate repetitive data validation, reconciliation, reporting, and analysis tasks while producing professional, audit-friendly outputs.

---

# Current Release

## v0.2 Release Candidate 1

### Excel Comparison

Completed features:

* Single primary key comparison
* Composite primary key comparison
* Modified record detection
* New record detection
* Deleted record detection
* Cell-level comparison
* Column statistics
* Validation framework
* Validation summary reporting
* Duplicate primary key reporting
* Numeric tolerance
* Professional Excel reporting

Status:

**Ready for Internal User Acceptance Testing (UAT)**

---

# Planned for v0.3

Focus: Enhanced Comparison Capabilities

## Comparison Engine

* Date normalization before comparison
* Optional case-insensitive comparison
* Optional whitespace-insensitive comparison
* Multiple worksheet comparison
* Entire workbook comparison
* Optional column totals and record counts
* Optional "Matched by Tolerance" worksheet
* Comparison profiles (saved settings)

## Validation

* Enhanced validation diagnostics
* Additional actionable validation details
* Improved summary reporting

## Reports

* Report customization options
* User-selectable worksheets
* Improved formatting

---

# Planned for v0.4

Focus: Desktop User Experience

## Desktop Application

* Graphical User Interface (GUI)
* File browser dialogs
* Drag-and-drop workbook selection
* Progress indicator
* User preferences
* Recently used files

## Mapping

* Interactive column mapping
* Save mapping templates
* Ignore selected columns
* One-sided column support

---

# Planned for v0.5

Focus: Productivity

## Batch Processing

* Command-line mode
* Batch comparison
* Folder comparison
* Scheduled execution
* Configuration files

## Export Options

* CSV reports
* JSON reports
* HTML reports

---

# Planned for v1.0

Focus: Enterprise Release

## Reporting

* PDF reports
* Protected PDF option
* Digitally signed PDF option
* Corporate branding support

## Platform

* Standalone executable
* Windows installer
* Automatic update checking

## Enterprise Features

* Comparison history
* Audit logs
* Report archive
* Performance optimization
* Large workbook support

---

# Future Ideas

The following ideas have been identified for future evaluation.

## Excel Comparison

* Fuzzy matching
* Ignore calculated columns
* Compare CSV files
* Compare database exports
* Conditional formatting in reports
* Dashboard charts

## Additional BA Tools

The Excel Comparison module is the first tool within BA Toolkit.

Future modules may include:

* Data Profiling
* Data Quality Assessment
* Reconciliation Assistant
* Requirement Traceability Matrix Generator
* Test Case Generator
* Data Dictionary Generator
* Business Rule Validator
* SQL Result Comparator
* File Difference Analyzer
* Report Reconciliation Toolkit

---

# Guiding Principles

BA Toolkit is designed around the following principles:

* Business-first, not technology-first.
* Accuracy before speed.
* Clear and actionable reporting.
* Professional, audit-friendly output.
* Optional advanced features with sensible defaults.
* Extensible architecture for future tools.

---

# UAT First

Future development priorities will be driven primarily by User Acceptance Testing (UAT) feedback.

Features that provide the greatest value to users will take precedence over the current roadmap where appropriate.
