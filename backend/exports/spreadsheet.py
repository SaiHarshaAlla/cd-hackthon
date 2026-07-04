from __future__ import annotations

from io import BytesIO, StringIO

import pandas as pd


EXCEL_MEDIA_TYPE = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"


def table_to_dataframe(table: dict[str, dict[str, list[str]]]) -> pd.DataFrame:
    return pd.DataFrame({row: {col: "\n".join(entries) for col, entries in cols.items()} for row, cols in table.items()}).T


def sets_to_dataframe(first: dict[str, list[str]], follow: dict[str, list[str]]) -> pd.DataFrame:
    symbols = sorted(set(first) | set(follow))
    return pd.DataFrame(
        {
            "Non-terminal": symbols,
            "FIRST": [", ".join(first.get(symbol, [])) for symbol in symbols],
            "FOLLOW": [", ".join(follow.get(symbol, [])) for symbol in symbols],
        }
    )


def table_csv(table: dict[str, dict[str, list[str]]]) -> str:
    buffer = StringIO()
    table_to_dataframe(table).to_csv(buffer)
    return buffer.getvalue()


def sets_csv(first: dict[str, list[str]], follow: dict[str, list[str]]) -> str:
    buffer = StringIO()
    sets_to_dataframe(first, follow).to_csv(buffer, index=False)
    return buffer.getvalue()


def table_xlsx(table: dict[str, dict[str, list[str]]]) -> bytes:
    buffer = BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        table_to_dataframe(table).to_excel(writer, sheet_name="LL1 Table")
    return buffer.getvalue()


def sets_xlsx(first: dict[str, list[str]], follow: dict[str, list[str]]) -> bytes:
    buffer = BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        sets_to_dataframe(first, follow).to_excel(writer, sheet_name="FIRST FOLLOW", index=False)
    return buffer.getvalue()
