"""Type-aware export values for native Excel dates and percentages."""

from __future__ import annotations

import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

from localpilot.execution import cell_values_match
from localpilot.register import (
    DATE_HEADERS,
    SavedDateError,
    _inspect_sheet_cells,
    _local,
    decode_saved_date,
    read_xlsx_row,
)

PERCENT_HEADERS = frozenset({"bonus"})


def _is_percent_format(format_code: str) -> bool:
    return "%" in (format_code or "")


def _percent_display(raw_value: str) -> str:
    number = float(raw_value)
    percent = number * 100
    if percent == int(percent):
        return f"{int(percent)}%"
    text = f"{percent:.10f}".rstrip("0").rstrip(".")
    return f"{text}%"


def typed_export_values(path: Path, row_number: int) -> dict[str, str]:
    headers, raw = read_xlsx_row(path, row_number)
    date1904, _formats, cells = _inspect_sheet_cells(path)
    values = cells.get(int(row_number)) or {}
    decoded = dict(raw)
    for index, header in enumerate(headers, start=1):
        cell = values.get(index)
        if cell is None:
            continue
        raw_value = str(cell.get("value") or "")
        format_code = str(cell.get("format") or "")
        cell_type = cell.get("t") or None
        if header in DATE_HEADERS and raw_value:
            decoded[header] = decode_saved_date(
                cell_type=cell_type,
                raw_value=raw_value,
                format_code=format_code,
                date1904=date1904,
            )
        elif header in PERCENT_HEADERS and raw_value and _is_percent_format(format_code):
            decoded[header] = _percent_display(raw_value)
        elif header in PERCENT_HEADERS and raw_value.endswith("%"):
            decoded[header] = raw_value
    return decoded


def typed_row_failures(path: Path, row_number: int, evaluation: dict) -> list[str]:
    try:
        row = typed_export_values(path, row_number)
    except (SavedDateError, ValueError) as exc:
        return [str(exc)]
    failures: list[str] = []
    expected = evaluation.get("row") or {}
    headers = list(evaluation.get("headers") or expected.keys())
    for header in headers:
        if header not in expected:
            continue
        actual = "" if row.get(header) is None else str(row.get(header))
        right = "" if expected.get(header) is None else str(expected.get(header))
        if header in DATE_HEADERS or header in PERCENT_HEADERS:
            if actual != right:
                failures.append(f"{header}: {actual!r} != {right!r}")
            continue
        if not cell_values_match(actual, right):
            failures.append(f"{header}: {actual!r} != {right!r}")
    return failures


def typed_workbook_rows(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    header_names, _ = read_xlsx_row(path, 1)
    names = header_names
    rows: list[dict[str, str]] = []
    with zipfile.ZipFile(path) as archive:
        sheet = ET.fromstring(archive.read("xl/worksheets/sheet1.xml"))
    row_ids = []
    for row in sheet.iter():
        if _local(row.tag) == "row":
            row_ids.append(int(row.attrib["r"]))
    for row_id in sorted(idx for idx in row_ids if idx > 1):
        values = typed_export_values(path, row_id)
        if any(str(values.get(header) or "").strip() for header in names):
            rows.append({header: str(values.get(header) or "") for header in names})
    return names, rows
