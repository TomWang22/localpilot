"""Controlled Numbers export targeting only the working workbook path."""

from __future__ import annotations

import hashlib
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))


class SaveExportTests(unittest.TestCase):
    def test_export_writes_only_the_configured_working_path(self) -> None:
        from localpilot.save_export import ControlledWorkbookExport

        root = Path(tempfile.mkdtemp())
        working = root / "working.xlsx"
        original = root / "original.xlsx"
        working.write_bytes(b"old-working")
        original.write_bytes(b"original-bytes")
        original_hash = hashlib.sha256(original.read_bytes()).hexdigest()
        calls: list[tuple[str, str]] = []

        def runner(document_name: str, destination: Path) -> None:
            calls.append((document_name, str(destination)))
            destination.write_bytes(b"exported-working")

        exporter = ControlledWorkbookExport(
            document_name="New-Hire-Onboarding-Register-WORKING",
            working_path=working,
            original_path=original,
            original_sha256=original_hash,
            runner=runner,
        )
        result = exporter.export()
        self.assertTrue(result.ok)
        self.assertEqual(working.read_bytes(), b"exported-working")
        self.assertEqual(original.read_bytes(), b"original-bytes")
        self.assertEqual(len(calls), 1)
        self.assertEqual(calls[0][0], "New-Hire-Onboarding-Register-WORKING")
        self.assertNotEqual(Path(calls[0][1]), original)

    def test_export_refuses_when_original_hash_changes(self) -> None:
        from localpilot.save_export import ControlledWorkbookExport

        root = Path(tempfile.mkdtemp())
        working = root / "working.xlsx"
        original = root / "original.xlsx"
        working.write_bytes(b"old-working")
        original.write_bytes(b"changed")
        exporter = ControlledWorkbookExport(
            document_name="New-Hire-Onboarding-Register-WORKING",
            working_path=working,
            original_path=original,
            original_sha256=hashlib.sha256(b"original-bytes").hexdigest(),
            runner=lambda *_: None,
        )
        result = exporter.export()
        self.assertFalse(result.ok)
        self.assertEqual(working.read_bytes(), b"old-working")


if __name__ == "__main__":
    unittest.main()
