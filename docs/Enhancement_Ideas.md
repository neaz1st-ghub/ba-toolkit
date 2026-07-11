# BA Toolkit Enhancement Roadmap

This document records approved ideas for future releases.

The objective is to keep Release 0.1 stable while providing a structured roadmap for future development.

---

# Version 0.2 (High Priority)

## Comparison Engine

- Support multiple Primary Keys (comma separated)
- Case-insensitive Primary Key lookup
- Improved Validation Report
    - Duplicate key count
    - Sample duplicate keys
    - More actionable validation messages
- Compare multiple worksheets
- Compare entire workbooks
- Optional control totals
    - Row count comparison
    - Numeric column totals
- Date normalization before comparison
- Optional notification when date formats differ

---

## User Options

All comparison options should remain STRICT by default.

Optional user-selectable settings:

- Ignore letter case
- Ignore leading/trailing spaces
- Ignore multiple spaces
- Ignore Blank vs NULL
- Numeric tolerance
- Enable control totals

---

## Dashboard

- Professional formatting
- Improved status highlighting
- Better section layout
- Optional charts

---

# Version 0.3

## User Experience

- Browse dialog for Excel files
- Recent folders
- Remember previous settings
- Drag & Drop files
- Progress indicator
- Cancel comparison

---

## Reports

Additional output formats:

- PDF Report
- HTML Report
- CSV Export
- JSON Export

PDF options:

- Protected PDF
- Digitally Signed PDF

---

## Validation

Additional validation rules:

- Mixed data types
- Unexpected blank values
- Duplicate column names
- Missing mandatory columns
- Date format inconsistency report

---

# Version 1.0

## Desktop Application

- Professional GUI
- Windows executable (.exe)
- No Python installation required
- Simple deployment for end users

This version will be suitable for User Acceptance Testing (UAT) and wider distribution.

---

# Enterprise Features

- Batch comparison
- Folder comparison
- Command Line Interface (CLI)
- Configuration files
- Scheduled execution
- Logging
- Audit trail

---

# Long-Term Ideas

- Compare databases
- Compare CSV files
- Compare XML
- Compare JSON
- Compare APIs
- Folder synchronization
- Report templates
- Plugin architecture
- REST API
- Cloud version

---

# Design Principles

Every new feature should follow these principles:

1. Accuracy is more important than speed.
2. Strict comparison remains the default.
3. Optional behaviour must always be user-controlled.
4. Reports should be understandable by business users.
5. The comparison engine must remain independent of the user interface.
6. BA Toolkit should evolve as a collection of independent Business Analyst tools rather than a single-purpose application.