"""Whitespace-normalized evidence matching and source-identity grounding."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from test_extract import SOURCE_TEXT, sample_extraction


class EvidenceGroundingTests(unittest.TestCase):
    def test_line_break_and_repeated_whitespace_are_accepted(self) -> None:
        from localpilot.extract import validate_extraction

        payload = sample_extraction()
        for item in payload["facts"]:
            if item["field"] == "name":
                item["evidence"] = (
                    "Sample Person (E-0001) will join as Sample Role in Sample Dept, part-time, "
                    "beginning 2027-02-01."
                )
            if item["field"] == "manager":
                item["evidence"] = "Manager:   Sample Manager."
        result = validate_extraction(
            payload,
            source_text=SOURCE_TEXT,
            message_identity="TEACH-002",
        )
        self.assertTrue(result.ok, result.reasons)
        self.assertEqual(SOURCE_TEXT.splitlines()[2].endswith("part-time,"), True)

    def test_changed_numeric_values_are_rejected(self) -> None:
        from localpilot.extract import validate_extraction

        payload = sample_extraction()
        for item in payload["facts"]:
            if item["field"] == "hourly_rate":
                item["evidence"] = "Pay is 11.00 USD per hour, weekly."
        result = validate_extraction(
            payload,
            source_text=SOURCE_TEXT,
            message_identity="TEACH-002",
        )
        self.assertFalse(result.ok)
        self.assertTrue(any("hourly_rate" in reason for reason in result.reasons))

    def test_invented_quotations_are_rejected(self) -> None:
        from localpilot.extract import validate_extraction

        payload = sample_extraction()
        for item in payload["facts"]:
            if item["field"] == "location":
                item["evidence"] = "Location: Invented Site."
        result = validate_extraction(
            payload,
            source_text=SOURCE_TEXT,
            message_identity="TEACH-002",
        )
        self.assertFalse(result.ok)
        self.assertTrue(any("location" in reason for reason in result.reasons))

    def test_source_identity_comes_from_ingestion_metadata(self) -> None:
        from localpilot.extract import assemble_extraction, message_identity_from_source

        self.assertEqual(message_identity_from_source(SOURCE_TEXT), "TEACH-002")
        payload = sample_extraction()
        payload["facts"] = [
            item for item in payload["facts"] if item["field"] != "source_email_identifier"
        ]
        assembled = assemble_extraction(
            payload,
            source_text=SOURCE_TEXT,
            message_identity="TEACH-002",
        )
        self.assertTrue(assembled.ok, assembled.reasons)
        facts = {item["field"]: item for item in assembled.extraction["facts"]}
        self.assertEqual(facts["source_email_identifier"]["value"], "TEACH-002")
        self.assertEqual(facts["source_email_identifier"]["provenance"]["owner"], "controller")

    def test_compensation_guidance_does_not_supply_employee_answers(self) -> None:
        from localpilot.extract import EXTRACTION_PROMPT, extraction_schema_text

        blob = EXTRACTION_PROMPT + "\n" + extraction_schema_text()
        self.assertIn("hourly", blob.lower())
        self.assertIn("salary", blob.lower())
        self.assertNotIn("source_email_identifier", blob)
        for secret in ("E-1408", "Inventory Clerk", "22.50", "Mei Chen", "hourly rate 22.50"):
            self.assertNotIn(secret, blob)


if __name__ == "__main__":
    unittest.main()
