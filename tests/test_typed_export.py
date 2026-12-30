"""Type-aware export verification for native Excel dates and percentages."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from test_saved_dates import HEADERS, sample_row, write_typed_xlsx


class TypedExportTests(unittest.TestCase):
    def test_native_excel_date_and_percentage_match_display_values(self) -> None:
        from localpilot.typed_export import typed_row_failures

        tmp = Path(tempfile.mkdtemp())
        path = tmp / "typed.xlsx"
        row = sample_row()
        row[5] = 46401
        row[11] = {"attrs": {"s": "3"}, "v": "0.08"}
        write_typed_xlsx(path, [HEADERS, row])
        failures = typed_row_failures(
            path,
            2,
            {
                "headers": HEADERS,
                "row": {
                    "name": "Felix Ortega",
                    "employee ID": "E-1408",
                    "start date": "2027-01-14",
                    "bonus": "8%",
                },
            },
        )
        self.assertEqual(failures, [])

    def test_raw_serial_and_fraction_are_not_accepted_as_display_values(self) -> None:
        from localpilot.typed_export import typed_export_values

        tmp = Path(tempfile.mkdtemp())
        path = tmp / "typed.xlsx"
        row = sample_row()
        row[5] = 46401
        row[11] = {"attrs": {"s": "3"}, "v": "0.08"}
        write_typed_xlsx(path, [HEADERS, row])
        values = typed_export_values(path, 2)
        self.assertEqual(values["start date"], "2027-01-14")
        self.assertEqual(values["bonus"], "8%")
        self.assertNotEqual(values["start date"], "46401")
        self.assertNotEqual(values["bonus"], "0.08")

    def test_builtin_excel_percent_format_is_decoded(self) -> None:
        from localpilot.typed_export import typed_export_values

        tmp = Path(tempfile.mkdtemp())
        path = tmp / "typed.xlsx"
        row = sample_row()
        row[5] = 46401
        row[11] = {"attrs": {"s": "4"}, "v": "0.08"}
        write_typed_xlsx(path, [HEADERS, row])
        values = typed_export_values(path, 2)
        self.assertEqual(values["bonus"], "8%")
        self.assertEqual(values["start date"], "2027-01-14")


if __name__ == "__main__":
    unittest.main()
