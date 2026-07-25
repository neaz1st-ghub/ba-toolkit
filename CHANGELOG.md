# CHANGELOG

All notable changes to **BA Toolkit** will be documented in this file.

The project follows a milestone-based versioning approach during development.

---

# [0.2 RC1] - 2026-07

## Added

### Excel Comparison Module

* Compare two Excel workbooks using business keys.
* Support for both single and composite primary keys.
* Detection of:

  * Modified records
  * New records
  * Deleted records
* Cell-level comparison with detailed change reporting.
* Column-wise comparison statistics.

### Validation Framework

* Primary key existence validation.
* Blank primary key validation.
* Duplicate primary key detection.
* Column structure validation.
* Comparison automatically stops when validation fails.

### Validation Reporting

* Validation Summary worksheet.
* Duplicate Primary Keys worksheet.
* Workbook and worksheet identification.
* Duplicate occurrence counts.
* Original Excel row numbers.

### Reporting

* Professional Dashboard worksheet.
* Execution time reporting.
* Timestamp generation.
* Dynamic worksheet names.
* Improved status highlighting.
* Summary statistics.

### Comparison Options Framework

* Centralized comparison configuration.
* Foundation for future comparison features.

### Numeric Tolerance

* Optional numeric tolerance.
* Applied only to numeric values.
* User configurable.
* Values within tolerance treated as matched.
* Dashboard reports:

  * Numeric Tolerance
  * Matched by Tolerance

---

## Changed

* Report generation redesigned for validation-first workflow.
* Validation reports now contain actionable business information.
* Composite key support implemented throughout comparison engine.
* Internal architecture refactored for future extensibility.
* Dashboard layout improved for readability.

---

## Fixed

* Composite primary key handling.
* Validation report generation.
* Dynamic worksheet naming.
* Incorrect validation summary reporting.
* Regression issues related to missing primary keys.
* Duplicate primary key reporting.
* Worksheet creation after validation failures.
* Various formatting and reporting issues.

---

# [0.1.1] - 2026-07

## Added

* Improved dashboard timestamp format.
* Status highlighting.
* Documentation updates.
* Initial project structure.

---

# [0.1] - 2026-07

## Initial Release

### Added

* Initial Excel comparison engine.
* Excel report generation.
* Dashboard.
* Modified records report.
* New records report.
* Deleted records report.
* Column statistics.
* Basic validation.


## Version 0.2 RC2

### Added
- Column Mapping support
- Ignore Columns
- Mapping validation
- Aggregated validation errors
- Primary Key protection

### Improved
- Cleaner progress messages
- Better validation reporting
- Output folder handling
- Warning suppression