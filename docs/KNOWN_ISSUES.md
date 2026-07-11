# Known Issues

## Release 0.1.1

### 1. Dashboard Status Formatting

**Status:** Minor

Currently the dashboard status formatting applies the background fill to multiple cells instead of only the status value cell.

This does not affect report accuracy and will be corrected in Release 0.2.

---

### 2. openpyxl Header/Footer Warning

When some Excel files are opened, openpyxl displays:

```
UserWarning:
Cannot parse header or footer so it will be ignored
```

This warning originates from openpyxl and does not affect comparison results.

---

### 3. Case Sensitive Primary Key

Primary Key matching is currently case sensitive.

Example:

```
ACCNO
```

works, while

```
accno
```

does not.

This is planned for improvement in Release 0.2.