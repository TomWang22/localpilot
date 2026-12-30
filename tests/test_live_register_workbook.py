"""Read-only integration checks against the preserved working workbook."""

from __future__ import annotations

import hashlib
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

UPSTREAM = Path(__file__).resolve().parents[2] / "localpilot-upstream" / "openclaw-explore"
WORKING = UPSTREAM / "onboarding-register" / "workbook" / "working" / "New-Hire-Onboarding-Register-WORKING.xlsx"
ORIGINAL = UPSTREAM / "onboarding-register" / "workbook" / "New-Hire-Onboarding-Register.xlsx"
EXPECTED_ORIGINAL_HASH = "d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69"
EXPECTED_WORKING_HASH = "c723c280609adb8145c974f591aba18fa07b62b6b843a43995031f91cb06df64"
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


class LiveWorkbookReadTests(unittest.TestCase):
    def test_working_workbook_headers_are_readable_without_writes(self) -> None:
        from localpilot.register import read_xlsx_row, read_xlsx_verification_row

        if not WORKING.is_file() or not ORIGINAL.is_file():
            self.skipTest("Preserved onboarding workbooks are not present.")
        before_working = sha256(WORKING)
        before_original = sha256(ORIGINAL)
        headers, raw = read_xlsx_row(WORKING, 3)
        _decoded_headers, decoded = read_xlsx_verification_row(WORKING, 3)
        self.assertEqual(headers, HEADERS)
        self.assertEqual(raw["name"], "Felix Ortega")
        self.assertEqual(raw["start date"], "46401")
        self.assertEqual(decoded["start date"], "2027-01-14")
        self.assertEqual(decoded["hourly rate"], "22.5")
        self.assertEqual(sha256(WORKING), before_working)
        self.assertEqual(sha256(ORIGINAL), before_original)
        self.assertEqual(before_working, EXPECTED_WORKING_HASH)
        self.assertEqual(before_original, EXPECTED_ORIGINAL_HASH)


if __name__ == "__main__":
    unittest.main()
