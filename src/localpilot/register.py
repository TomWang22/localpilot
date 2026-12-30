"""Numbers observation parsing and read-only workbook inspection."""

from __future__ import annotations

import re
import zipfile
from datetime import date, datetime, timedelta
from pathlib import Path
from xml.etree import ElementTree as ET

from localpilot.execution import cell_values_match

DATE_HEADERS = frozenset({"start date"})
ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
BUILTIN_DATE_FORMATS = {
    14: "mm-dd-yy",
    15: "d-mmm-yy",
    16: "d-mmm",
    17: "mmm-yy",
    22: "m/d/yy h:mm",
    27: "m/d/yy",
    28: "m/d/yy",
    29: "m/d/yy",
    30: "m/d/yy",
    31: "m/d/yy",
    36: "m/d/yy",
    50: "m/d/yy",
    51: "m/d/yy",
    52: "m/d/yy",
    53: "m/d/yy",
    54: "m/d/yy",
    55: "m/d/yy",
    56: "m/d/yy",
    57: "m/d/yy",
    58: "m/d/yy",
}
BUILTIN_TIME_FORMATS = frozenset({18, 19, 20, 21, 32, 33, 34, 35, 45, 46, 47})
BUILTIN_PERCENT_FORMATS = {
    9: "0%",
    10: "0.00%",
}


class SavedDateError(ValueError):
    """Raised when a date field cannot be decoded unambiguously."""

CELL_RE = re.compile(
    r'AXCell (?:"(?P<quoted>[^"]*)"|\(no text\)) table_row=(?P<row>\d+) table_col=(?P<col>[A-Z]+)'
)


def parse_observation_cells(text: str) -> dict[tuple[str, str], str]:
    cells: dict[tuple[str, str], str] = {}
    for match in CELL_RE.finditer(text or ""):
        value = match.group("quoted")
        if value == "Is Editing":
            cells[(match.group("row"), match.group("col"))] = ""
        else:
            cells[(match.group("row"), match.group("col"))] = "" if value is None else value
    return cells


def parse_observation_headers(text: str) -> dict[str, str]:
    return {
        col: value
        for (row, col), value in parse_observation_cells(text).items()
        if row == "1"
    }


def parse_observation_row(text: str, table_row: str) -> dict[str, str]:
    return {
        col: value
        for (row, col), value in parse_observation_cells(text).items()
        if row == str(table_row)
    }


def _local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def _col_index(cell_ref: str) -> int:
    letters = "".join(ch for ch in cell_ref if ch.isalpha())
    number = 0
    for ch in letters:
        number = number * 26 + (ord(ch.upper()) - 64)
    return number


def _cell_text(cell: ET.Element, shared: list[str]) -> str:
    kind = cell.attrib.get("t")
    if kind == "inlineStr":
        return "".join(node.text or "" for node in cell.iter() if _local(node.tag) == "t")
    if kind == "s":
        raw = next((node.text for node in cell if _local(node.tag) == "v"), None)
        if raw is None:
            return ""
        return shared[int(raw)]
    raw = next((node.text for node in cell if _local(node.tag) == "v"), None)
    return "" if raw is None else raw


def read_xlsx_grid(path: Path) -> dict[int, dict[int, str]]:
    with zipfile.ZipFile(path) as archive:
        shared: list[str] = []
        if "xl/sharedStrings.xml" in archive.namelist():
            root = ET.fromstring(archive.read("xl/sharedStrings.xml"))
            for item in root.iter():
                if _local(item.tag) != "si":
                    continue
                shared.append("".join(node.text or "" for node in item.iter() if _local(node.tag) == "t"))
        sheet = ET.fromstring(archive.read("xl/worksheets/sheet1.xml"))
    grid: dict[int, dict[int, str]] = {}
    for row in sheet.iter():
        if _local(row.tag) != "row":
            continue
        row_idx = int(row.attrib["r"])
        grid[row_idx] = {}
        for cell in row:
            if _local(cell.tag) != "c":
                continue
            ref = cell.attrib.get("r", "A1")
            grid[row_idx][_col_index(ref)] = _cell_text(cell, shared)
    return grid


def read_xlsx_row(path: Path, row_number: int) -> tuple[list[str], dict[str, str]]:
    before = Path(path).read_bytes()
    grid = read_xlsx_grid(path)
    after = Path(path).read_bytes()
    if before != after:
        raise RuntimeError("Workbook reader mutated the file.")
    header_row = grid.get(1) or {}
    width = max(header_row) if header_row else 0
    headers = [header_row.get(index, "") for index in range(1, width + 1)]
    values = grid.get(int(row_number)) or {}
    row = {headers[index]: values.get(index + 1, "") for index in range(len(headers))}
    return headers, row


def _truthy_flag(value: str | None) -> bool:
    return str(value or "").strip().lower() in {"1", "true", "yes"}


def _workbook_date1904(archive: zipfile.ZipFile) -> bool:
    if "xl/workbook.xml" not in archive.namelist():
        return False
    root = ET.fromstring(archive.read("xl/workbook.xml"))
    for node in root.iter():
        if _local(node.tag) == "workbookPr":
            return _truthy_flag(node.attrib.get("date1904"))
    return False


def _style_formats(archive: zipfile.ZipFile) -> list[str]:
    if "xl/styles.xml" not in archive.namelist():
        return []
    root = ET.fromstring(archive.read("xl/styles.xml"))
    custom: dict[int, str] = {}
    for node in root.iter():
        if _local(node.tag) != "numFmt":
            continue
        try:
            custom[int(node.attrib.get("numFmtId", ""))] = str(node.attrib.get("formatCode") or "")
        except ValueError:
            continue
    formats: list[str] = []
    cell_xfs = None
    for node in root:
        if _local(node.tag) == "cellXfs":
            cell_xfs = node
            break
    if cell_xfs is None:
        return formats
    for xf in list(cell_xfs):
        if _local(xf.tag) != "xf":
            continue
        try:
            fmt_id = int(xf.attrib.get("numFmtId", "0"))
        except ValueError:
            formats.append("")
            continue
        if fmt_id in custom:
            formats.append(custom[fmt_id])
        elif fmt_id in BUILTIN_DATE_FORMATS:
            formats.append(BUILTIN_DATE_FORMATS[fmt_id])
        elif fmt_id in BUILTIN_TIME_FORMATS:
            formats.append("h:mm:ss")
        elif fmt_id in BUILTIN_PERCENT_FORMATS:
            formats.append(BUILTIN_PERCENT_FORMATS[fmt_id])
        elif fmt_id == 0:
            formats.append("General")
        else:
            formats.append("")
    return formats


def _shared_strings(archive: zipfile.ZipFile) -> list[str]:
    shared: list[str] = []
    if "xl/sharedStrings.xml" not in archive.namelist():
        return shared
    root = ET.fromstring(archive.read("xl/sharedStrings.xml"))
    for item in root.iter():
        if _local(item.tag) != "si":
            continue
        shared.append("".join(node.text or "" for node in item.iter() if _local(node.tag) == "t"))
    return shared


def _cell_format(cell: ET.Element, formats: list[str]) -> str:
    raw = cell.attrib.get("s")
    if raw is None:
        return "General"
    try:
        index = int(raw)
    except ValueError:
        return ""
    if index < 0 or index >= len(formats):
        return ""
    return formats[index]


def _normalized_format(format_code: str) -> str:
    text = format_code or ""
    text = re.sub(r'"[^"]*"', "", text)
    text = re.sub(r"\[[^\]]*\]", "", text)
    text = text.replace("\\", "")
    return text.lower()


def _is_date_format(format_code: str) -> bool:
    text = _normalized_format(format_code)
    if not text or text == "general":
        return False
    return any(token in text for token in ("y", "d"))


def _has_time_component(format_code: str) -> bool:
    text = _normalized_format(format_code)
    return any(token in text for token in ("h", "s"))


def excel_serial_to_iso(serial: float, *, date1904: bool) -> str:
    if serial != int(serial):
        raise SavedDateError("Date serial includes a time component.")
    whole = int(serial)
    if date1904:
        if whole < 0:
            raise SavedDateError("Date serial is outside the 1904 date system.")
        decoded = date(1904, 1, 1) + timedelta(days=whole)
        return decoded.isoformat()
    if whole < 1:
        raise SavedDateError("Date serial is outside the 1900 date system.")
    if whole == 60:
        raise SavedDateError("Date serial 60 is the ambiguous 1900 leap-day representation.")
    if whole < 60:
        decoded = date(1899, 12, 31) + timedelta(days=whole)
    else:
        decoded = date(1899, 12, 30) + timedelta(days=whole)
    return decoded.isoformat()


def decode_saved_date(
    *,
    cell_type: str | None,
    raw_value: str,
    format_code: str,
    date1904: bool,
) -> str:
    value = "" if raw_value is None else str(raw_value).strip()
    if value == "":
        return ""
    kind = cell_type or "n"
    if kind in {"s", "inlineStr", "str"}:
        if ISO_DATE_RE.match(value):
            date.fromisoformat(value)
            return value
        raise SavedDateError("Date field text is not an ISO date.")
    if kind == "d":
        text = value.replace("Z", "")
        try:
            parsed = datetime.fromisoformat(text)
        except ValueError as exc:
            raise SavedDateError("ISO datetime cell could not be decoded.") from exc
        if parsed.time() != datetime.min.time():
            raise SavedDateError("Date field includes a time component.")
        return parsed.date().isoformat()
    if kind not in {"n", ""}:
        raise SavedDateError("Date field cell type is not a native date or ISO text.")
    if not _is_date_format(format_code):
        raise SavedDateError("Numeric date field lacks a date number format.")
    if _has_time_component(format_code):
        raise SavedDateError("Date field number format includes a time component.")
    try:
        serial = float(value)
    except ValueError as exc:
        raise SavedDateError("Date field numeric value could not be decoded.") from exc
    return excel_serial_to_iso(serial, date1904=date1904)


def _inspect_sheet_cells(path: Path) -> tuple[bool, list[str], dict[int, dict[int, dict[str, str]]]]:
    with zipfile.ZipFile(path) as archive:
        date1904 = _workbook_date1904(archive)
        formats = _style_formats(archive)
        shared = _shared_strings(archive)
        sheet = ET.fromstring(archive.read("xl/worksheets/sheet1.xml"))
    cells: dict[int, dict[int, dict[str, str]]] = {}
    for row in sheet.iter():
        if _local(row.tag) != "row":
            continue
        row_idx = int(row.attrib["r"])
        cells[row_idx] = {}
        for cell in row:
            if _local(cell.tag) != "c":
                continue
            ref = cell.attrib.get("r", "A1")
            cells[row_idx][_col_index(ref)] = {
                "t": cell.attrib.get("t") or "",
                "format": _cell_format(cell, formats),
                "value": _cell_text(cell, shared),
            }
    return date1904, formats, cells


def read_xlsx_verification_row(path: Path, row_number: int) -> tuple[list[str], dict[str, str]]:
    before = Path(path).read_bytes()
    headers, raw = read_xlsx_row(path, row_number)
    date1904, _formats, cells = _inspect_sheet_cells(path)
    values = cells.get(int(row_number)) or {}
    row = dict(raw)
    for index, header in enumerate(headers, start=1):
        if header not in DATE_HEADERS:
            continue
        cell = values.get(index)
        if cell is None or cell.get("value", "") == "":
            row[header] = ""
            continue
        row[header] = decode_saved_date(
            cell_type=cell.get("t") or None,
            raw_value=cell.get("value", ""),
            format_code=cell.get("format", ""),
            date1904=date1904,
        )
    after = Path(path).read_bytes()
    if before != after:
        raise RuntimeError("Workbook reader mutated the file.")
    return headers, row


def saved_row_failures(path: Path, row_number: int, evaluation: dict) -> list[str]:
    try:
        _headers, row = read_xlsx_verification_row(path, row_number)
    except SavedDateError as exc:
        return [f"start date: {exc}"]
    failures: list[str] = []
    expected = evaluation.get("row") or {}
    headers = list(evaluation.get("headers") or expected.keys())
    for header in headers:
        actual = "" if row.get(header) is None else str(row.get(header))
        right = "" if expected.get(header) is None else str(expected.get(header))
        if header in DATE_HEADERS:
            if actual != right:
                failures.append(f"{header}: {actual!r} != {right!r}")
            continue
        if not cell_values_match(actual, right):
            failures.append(f"{header}: {actual!r} != {right!r}")
    return failures
