"""
BA Toolkit - excel.py

Read Excel workbooks.
"""

from pathlib import Path

import pandas as pd


def read_excel_file(file_path: str) -> pd.DataFrame:
    """
    Read an Excel workbook.

    Returns
    -------
    pandas.DataFrame
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    return pd.read_excel(path)