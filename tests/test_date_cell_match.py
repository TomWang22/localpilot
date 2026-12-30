"""Committed spreadsheet dates may display in an equivalent local format."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))


class DateCellMatchTests(unittest.TestCase):
    def test_equivalent_committed_date_display_matches_entered_date(self) -> None:
        from localpilot.execution import cell_values_match

        self.assertTrue(cell_values_match("9 Feb 27", "9 February 2027"))
        self.assertTrue(cell_values_match("2027-02-09", "9 February 2027"))

    def test_different_dates_do_not_match(self) -> None:
        from localpilot.execution import cell_values_match

        self.assertFalse(cell_values_match("10 Feb 27", "9 February 2027"))
        self.assertFalse(cell_values_match("Harper Quinn", "9 February 2027"))


if __name__ == "__main__":
    unittest.main()
