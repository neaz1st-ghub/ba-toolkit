"""
BA Toolkit
Version: 0.2 RC1

Report generation module.
Read Excel workbooks.
"""

from csv import excel
from pathlib import Path

import warnings

import pandas as pd


def read_excel_file(file_path: str) -> tuple[pd.DataFrame, str]:
    """
    Read the first worksheet from an Excel workbook.

    Returns
    -------
    tuple[pandas.DataFrame, str]
        DataFrame and worksheet name.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")


    excel = pd.ExcelFile(path)

    sheet_name = excel.sheet_names[0]

    with warnings.catch_warnings():

        warnings.filterwarnings(
            "ignore",
            message="Cannot parse header or footer so it will be ignored",
            category=UserWarning,
        )

        df = pd.read_excel(
            excel,
        sheet_name=sheet_name,
        )


    return df, sheet_name