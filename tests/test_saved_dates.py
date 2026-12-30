"""Type-aware saved-workbook date verification."""

from __future__ import annotations

import hashlib
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from xml.etree.ElementTree import Element, SubElement, tostring

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
HEADERS = [
    "name",
    "employee ID",
    "job title",
    "department",
    "employment type",
    "start date",
    "salary",
    "hourly rate",
    "compensation basis",
    "currency",
    "pay frequency",
    "bonus",
    "manager",
    "location",
    "onboarding status",
    "source email identifier",
    "notes",
]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_typed_xlsx(
    path: Path,
    rows: list[list[object]],
    *,
    date1904: bool = False,
    date_format: str = "yyyy-mm-dd",
    date_num_fmt_id: str = "164",
) -> None:
    workbook = Element("workbook", xmlns=NS)
    if date1904:
        SubElement(workbook, "workbookPr", date1904="1")
    sheets = SubElement(workbook, "sheets")
    SubElement(sheets, "sheet", name="Register", sheetId="1")

    styles = Element("styleSheet", xmlns=NS)
    num_fmts = SubElement(styles, "numFmts", count="3")
    SubElement(num_fmts, "numFmt", numFmtId="0", formatCode="General")
    SubElement(num_fmts, "numFmt", numFmtId=date_num_fmt_id, formatCode=date_format)
    SubElement(num_fmts, "numFmt", numFmtId="165", formatCode="0%")
    cell_xfs = SubElement(styles, "cellXfs", count="5")
    SubElement(cell_xfs, "xf", numFmtId="0")
    SubElement(cell_xfs, "xf", numFmtId=date_num_fmt_id, applyNumberFormat="1")
    SubElement(cell_xfs, "xf", numFmtId="0", applyNumberFormat="1")
    SubElement(cell_xfs, "xf", numFmtId="165", applyNumberFormat="1")
    SubElement(cell_xfs, "xf", numFmtId="9", applyNumberFormat="1")

    sheet = Element("worksheet", xmlns=NS)
    data = SubElement(sheet, "sheetData")
    for r_idx, row in enumerate(rows, start=1):
        row_el = SubElement(data, "row", r=str(r_idx))
        for c_idx, value in enumerate(row, start=1):
            if value in ("", None):
                continue
            ref = f"{chr(64 + c_idx)}{r_idx}"
            header = HEADERS[c_idx - 1] if r_idx > 1 and c_idx <= len(HEADERS) else ""
            if isinstance(value, dict):
                cell = SubElement(row_el, "c", r=ref, **{k: str(v) for k, v in value.get("attrs", {}).items()})
                if "v" in value:
                    v_el = SubElement(cell, "v")
                    v_el.text = str(value["v"])
                if "inline" in value:
                    cell.set("t", "inlineStr")
                    is_el = SubElement(cell, "is")
                    t_el = SubElement(is_el, "t")
                    t_el.text = str(value["inline"])
                continue
            if r_idx > 1 and header == "start date" and isinstance(value, (int, float)):
                cell = SubElement(row_el, "c", r=ref, s="1")
                v_el = SubElement(cell, "v")
                v_el.text = str(value)
                continue
            if r_idx > 1 and header in {"salary", "hourly rate", "bonus"} and isinstance(value, (int, float)):
                cell = SubElement(row_el, "c", r=ref, s="2")
                v_el = SubElement(cell, "v")
                v_el.text = str(value)
                continue
            cell = SubElement(row_el, "c", r=ref, t="inlineStr")
            is_el = SubElement(cell, "is")
            t_el = SubElement(is_el, "t")
            t_el.text = str(value)

    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr(
            "[Content_Types].xml",
            """<?xml version="1.0"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"></Types>""",
        )
        archive.writestr("xl/workbook.xml", tostring(workbook, encoding="unicode"))
        archive.writestr("xl/styles.xml", tostring(styles, encoding="unicode"))
        archive.writestr("xl/worksheets/sheet1.xml", tostring(sheet, encoding="unicode"))


def sample_row(**overrides: object) -> list[object]:
    row: list[object] = [
        "Felix Ortega",
        "E-1408",
        "Inventory Clerk",
        "Operations",
        "part-time",
        46401,
        "",
        22.5,
        "hourly",
        "USD",
        "weekly",
        "",
        "Mei Chen",
        "Newark warehouse",
        "scheduled orientation",
        "TEACH-002",
        "",
    ]
    for header, value in overrides.items():
        row[HEADERS.index(header)] = value
    return row


class SavedDateVerificationTests(unittest.TestCase):
    def test_native_1900_date_matches_expected_iso_date(self) -> None:
        from localpilot.register import read_xlsx_verification_row

        path = Path(tempfile.mkdtemp()) / "working.xlsx"
        write_typed_xlsx(path, [HEADERS, sample_row()])
        before = sha256(path)
        _headers, row = read_xlsx_verification_row(path, 2)
        self.assertEqual(row["start date"], "2027-01-14")
        self.assertEqual(sha256(path), before)

    def test_native_1904_date_matches_expected_iso_date(self) -> None:
        from localpilot.register import read_xlsx_verification_row

        path = Path(tempfile.mkdtemp()) / "working.xlsx"
        write_typed_xlsx(path, [HEADERS, sample_row(**{"start date": 44939})], date1904=True)
        _headers, row = read_xlsx_verification_row(path, 2)
        self.assertEqual(row["start date"], "2027-01-14")

    def test_incorrect_native_date_is_rejected(self) -> None:
        from localpilot.evaluation import load_evaluation
        from localpilot.register import read_xlsx_verification_row, saved_row_failures

        path = Path(tempfile.mkdtemp()) / "working.xlsx"
        write_typed_xlsx(path, [HEADERS, sample_row(**{"start date": 46400})])
        _headers, row = read_xlsx_verification_row(path, 2)
        self.assertEqual(row["start date"], "2027-01-13")
        evaluation = load_evaluation(Path(__file__).resolve().parent / "fixtures" / "teach-002-evaluation.json")
        failures = saved_row_failures(path, 2, evaluation)
        self.assertTrue(any("start date" in item for item in failures))
        self.assertNotEqual(row["start date"], evaluation["row"]["start date"])

    def test_plain_numeric_serial_on_date_field_is_ambiguous(self) -> None:
        from localpilot.register import SavedDateError, read_xlsx_verification_row

        path = Path(tempfile.mkdtemp()) / "working.xlsx"
        write_typed_xlsx(
            path,
            [HEADERS, sample_row(**{"start date": {"v": 46401, "attrs": {"s": "2"}}})],
        )
        with self.assertRaises(SavedDateError):
            read_xlsx_verification_row(path, 2)

    def test_ordinary_numeric_fields_are_not_converted_to_dates(self) -> None:
        from localpilot.register import read_xlsx_row, read_xlsx_verification_row

        path = Path(tempfile.mkdtemp()) / "working.xlsx"
        write_typed_xlsx(path, [HEADERS, sample_row()])
        _raw_headers, raw = read_xlsx_row(path, 2)
        _headers, row = read_xlsx_verification_row(path, 2)
        self.assertEqual(raw["hourly rate"], "22.5")
        self.assertEqual(row["hourly rate"], "22.5")
        self.assertEqual(row["start date"], "2027-01-14")

    def test_iso_text_date_is_accepted(self) -> None:
        from localpilot.register import read_xlsx_verification_row

        path = Path(tempfile.mkdtemp()) / "working.xlsx"
        write_typed_xlsx(path, [HEADERS, sample_row(**{"start date": "2027-01-14"})])
        _headers, row = read_xlsx_verification_row(path, 2)
        self.assertEqual(row["start date"], "2027-01-14")

    def test_datetime_serial_with_time_is_rejected(self) -> None:
        from localpilot.register import SavedDateError, read_xlsx_verification_row

        path = Path(tempfile.mkdtemp()) / "working.xlsx"
        write_typed_xlsx(path, [HEADERS, sample_row(**{"start date": 46401.5})])
        with self.assertRaises(SavedDateError):
            read_xlsx_verification_row(path, 2)

    def test_1900_leap_day_serial_is_rejected(self) -> None:
        from localpilot.register import SavedDateError, read_xlsx_verification_row

        path = Path(tempfile.mkdtemp()) / "working.xlsx"
        write_typed_xlsx(path, [HEADERS, sample_row(**{"start date": 60})])
        with self.assertRaises(SavedDateError):
            read_xlsx_verification_row(path, 2)


if __name__ == "__main__":
    unittest.main()
