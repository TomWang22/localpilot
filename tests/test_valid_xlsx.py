"""Numbers-importable synthetic workbook writer."""

from __future__ import annotations

import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

from localpilot.register import read_xlsx_row
from write_valid_xlsx import required_ooxml_parts, write_valid_xlsx


class ValidXlsxTests(unittest.TestCase):
    def test_writer_produces_complete_ooxml_readable_by_localpilot(self) -> None:
        path = Path(tempfile.mkdtemp()) / "Capability-Register.xlsx"
        write_valid_xlsx(path, [["item", "quantity", "location"], ["", "", ""]])
        self.assertEqual(required_ooxml_parts(path), [])
        with zipfile.ZipFile(path) as archive:
            names = set(archive.namelist())
        self.assertIn("_rels/.rels", names)
        self.assertIn("xl/_rels/workbook.xml.rels", names)
        headers, row = read_xlsx_row(path, 1)
        self.assertEqual(headers, ["item", "quantity", "location"])
        self.assertEqual(row, {"item": "item", "quantity": "quantity", "location": "location"})

    def test_demo_fixture_is_not_a_complete_ooxml_package(self) -> None:
        from xlsx_fixture import write_xlsx

        path = Path(tempfile.mkdtemp()) / "Capability-Register.xlsx"
        write_xlsx(path, [["item", "quantity", "location"], ["", "", ""]])
        missing = required_ooxml_parts(path)
        self.assertTrue(missing)
