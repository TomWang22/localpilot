"""Numbers observation parsing and independent workbook verification."""

from __future__ import annotations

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


def write_xlsx(path: Path, rows: list[list[str]]) -> None:
    workbook = Element("workbook", xmlns=NS)
    sheets = SubElement(workbook, "sheets")
    SubElement(sheets, "sheet", name="Register", sheetId="1")
    sheet = Element("worksheet", xmlns=NS)
    data = SubElement(sheet, "sheetData")
    for r_idx, row in enumerate(rows, start=1):
        row_el = SubElement(data, "row", r=str(r_idx))
        for c_idx, value in enumerate(row, start=1):
            if value == "":
                continue
            ref = f"{chr(64 + c_idx)}{r_idx}"
            cell = SubElement(row_el, "c", r=ref, t="inlineStr")
            is_el = SubElement(cell, "is")
            t_el = SubElement(is_el, "t")
            t_el.text = value
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr(
            "[Content_Types].xml",
            """<?xml version="1.0"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"></Types>""",
        )
        archive.writestr("xl/workbook.xml", tostring(workbook, encoding="unicode"))
        archive.writestr("xl/worksheets/sheet1.xml", tostring(sheet, encoding="unicode"))


OBSERVE_ROW3 = """
Numbers: New-Hire-Onboarding-Register-WORKING
observation: s00000007
  element_id=35 AXCell "Felix Ortega" table_row=3 table_col=A
  element_id=36 AXCell (no text) table_row=3 table_col=B
  element_id=50 AXCell (no text) table_row=3 table_col=P
"""

OBSERVE_HEADERS = """
  element_id=3 AXCell "name" table_row=1 table_col=A
  element_id=4 AXCell "employee ID" table_row=1 table_col=B
  element_id=18 AXCell "source email identifier" table_row=1 table_col=P
"""


class RegisterObservationTests(unittest.TestCase):
    def test_parses_row_cells_and_blank_values(self) -> None:
        from localpilot.register import parse_observation_row

        parsed = parse_observation_row(OBSERVE_ROW3, table_row="3")
        self.assertEqual(parsed["A"], "Felix Ortega")
        self.assertEqual(parsed["B"], "")
        self.assertNotIn("Q", parsed)

    def test_parses_observed_headers(self) -> None:
        from localpilot.register import parse_observation_headers

        headers = parse_observation_headers(OBSERVE_HEADERS)
        self.assertEqual(headers["A"], "name")
        self.assertEqual(headers["B"], "employee ID")
        self.assertEqual(headers["P"], "source email identifier")


class WorkbookVerificationTests(unittest.TestCase):
    def test_reads_xlsx_without_writing_cells(self) -> None:
        from localpilot.register import read_xlsx_row

        path = Path(tempfile.mkdtemp()) / "working.xlsx"
        row = ["Felix Ortega"] + [""] * 16
        write_xlsx(path, [HEADERS, ["Priya Shah"] + [""] * 16, row])
        before = path.read_bytes()
        parsed_headers, parsed_row = read_xlsx_row(path, row_number=3)
        self.assertEqual(parsed_headers, HEADERS)
        self.assertEqual(parsed_row["name"], "Felix Ortega")
        self.assertEqual(parsed_row["salary"], "")
        self.assertEqual(path.read_bytes(), before)

    def test_evaluation_compare_requires_blank_inapplicable_fields(self) -> None:
        from localpilot.evaluation import compare_row, load_evaluation

        evaluation = load_evaluation(
            Path(__file__).resolve().parent / "fixtures" / "teach-002-evaluation.json"
        )
        matching = dict(evaluation["row"])
        mismatch = dict(evaluation["row"])
        mismatch["salary"] = "0"
        self.assertEqual(compare_row(matching, evaluation), [])
        failures = compare_row(mismatch, evaluation)
        self.assertTrue(failures)
        self.assertTrue(any("salary" in item for item in failures))


if __name__ == "__main__":
    unittest.main()
