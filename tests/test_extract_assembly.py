"""Controller-owned source identity and narrow compensation normalization."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from test_extract import SOURCE_TEXT, sample_extraction


def sample_model_extraction():
    payload = sample_extraction()
    payload["facts"] = [
        item for item in payload["facts"] if item["field"] != "source_email_identifier"
    ]
    return payload


def misplaced_compensation_extraction():
    payload = sample_model_extraction()
    for item in payload["facts"]:
        if item["field"] == "compensation_basis":
            item["status"] = "hourly"
            item["value"] = "hourly"
            item["evidence"] = "Pay is 10.00 USD per hour, weekly."
    return payload


class ModelSchemaTests(unittest.TestCase):
    def test_model_schema_omits_source_email_identifier(self) -> None:
        from localpilot.extract import MODEL_FACT_FIELDS, extraction_schema_text

        self.assertNotIn("source_email_identifier", MODEL_FACT_FIELDS)
        self.assertEqual(len(MODEL_FACT_FIELDS), 16)
        schema = extraction_schema_text()
        self.assertNotIn("source_email_identifier", schema)
        self.assertIn("16", schema)


class AssemblyTests(unittest.TestCase):
    def test_identifier_is_supplied_from_ingestion_metadata_with_provenance(self) -> None:
        from localpilot.extract import assemble_extraction, validate_extraction

        assembled = assemble_extraction(
            sample_model_extraction(),
            source_text=SOURCE_TEXT,
            message_identity="TEACH-002",
        )
        self.assertTrue(assembled.ok, assembled.reasons)
        facts = {item["field"]: item for item in assembled.extraction["facts"]}
        identifier = facts["source_email_identifier"]
        self.assertEqual(identifier["value"], "TEACH-002")
        self.assertEqual(identifier["status"], "present")
        self.assertEqual(identifier["provenance"]["owner"], "controller")
        self.assertEqual(identifier["provenance"]["source"], "ingestion_metadata")
        self.assertNotEqual(identifier["provenance"].get("origin"), "model_extraction")
        self.assertEqual(len(assembled.extraction["facts"]), 17)
        self.assertTrue(
            validate_extraction(
                assembled.extraction,
                source_text=SOURCE_TEXT,
                message_identity="TEACH-002",
            ).ok
        )

    def test_model_supplied_identifier_is_ignored(self) -> None:
        from localpilot.extract import assemble_extraction

        payload = sample_extraction()
        for item in payload["facts"]:
            if item["field"] == "source_email_identifier":
                item["value"] = "staffing@localpilot.example"
                item["evidence"] = "From: Warehouse Staffing <staffing@localpilot.example>"
        assembled = assemble_extraction(
            payload,
            source_text=SOURCE_TEXT,
            message_identity="TEACH-002",
        )
        self.assertTrue(assembled.ok, assembled.reasons)
        facts = {item["field"]: item for item in assembled.extraction["facts"]}
        self.assertEqual(facts["source_email_identifier"]["value"], "TEACH-002")
        self.assertEqual(
            facts["source_email_identifier"]["provenance"]["source"],
            "ingestion_metadata",
        )
        self.assertEqual(assembled.raw_extraction["facts"][-2]["value"], "staffing@localpilot.example")

    def test_assembly_does_not_use_evaluation_answers(self) -> None:
        from localpilot.extract import assemble_extraction

        assembled = assemble_extraction(
            sample_model_extraction(),
            source_text=SOURCE_TEXT,
            message_identity="TEACH-002",
        )
        blob = str(assembled.extraction)
        for secret in ("E-1408", "Inventory Clerk", "22.50", "Mei Chen"):
            self.assertNotIn(secret, blob)


class CompensationNormalizationTests(unittest.TestCase):
    def test_supported_category_in_status_and_value_is_normalized_to_present(self) -> None:
        from localpilot.extract import assemble_extraction

        assembled = assemble_extraction(
            misplaced_compensation_extraction(),
            source_text=SOURCE_TEXT,
            message_identity="TEACH-002",
        )
        self.assertTrue(assembled.ok, assembled.reasons)
        facts = {item["field"]: item for item in assembled.extraction["facts"]}
        self.assertEqual(facts["compensation_basis"]["status"], "present")
        self.assertEqual(facts["compensation_basis"]["value"], "hourly")
        raw_facts = {item["field"]: item for item in assembled.raw_extraction["facts"]}
        self.assertEqual(raw_facts["compensation_basis"]["status"], "hourly")
        self.assertTrue(assembled.transformations)
        self.assertEqual(assembled.transformations[0]["field"], "compensation_basis")
        self.assertEqual(assembled.transformations[0]["from_status"], "hourly")
        self.assertEqual(assembled.transformations[0]["to_status"], "present")

    def test_contradictory_compensation_status_and_value_are_rejected(self) -> None:
        from localpilot.extract import assemble_extraction

        payload = misplaced_compensation_extraction()
        for item in payload["facts"]:
            if item["field"] == "compensation_basis":
                item["value"] = "salary"
        assembled = assemble_extraction(
            payload,
            source_text=SOURCE_TEXT,
            message_identity="TEACH-002",
        )
        self.assertFalse(assembled.ok)
        self.assertTrue(any("compensation_basis" in reason for reason in assembled.reasons))

    def test_unsupported_compensation_status_is_rejected(self) -> None:
        from localpilot.extract import assemble_extraction

        payload = misplaced_compensation_extraction()
        for item in payload["facts"]:
            if item["field"] == "compensation_basis":
                item["status"] = "weekly"
                item["value"] = "weekly"
        assembled = assemble_extraction(
            payload,
            source_text=SOURCE_TEXT,
            message_identity="TEACH-002",
        )
        self.assertFalse(assembled.ok)

    def test_unsupported_compensation_evidence_is_rejected(self) -> None:
        from localpilot.extract import assemble_extraction

        payload = misplaced_compensation_extraction()
        for item in payload["facts"]:
            if item["field"] == "compensation_basis":
                item["evidence"] = "No bonus stated."
        assembled = assemble_extraction(
            payload,
            source_text=SOURCE_TEXT,
            message_identity="TEACH-002",
        )
        self.assertFalse(assembled.ok)

    def test_generic_invalid_status_is_not_normalized(self) -> None:
        from localpilot.extract import assemble_extraction

        payload = sample_model_extraction()
        for item in payload["facts"]:
            if item["field"] == "manager":
                item["status"] = "known"
        assembled = assemble_extraction(
            payload,
            source_text=SOURCE_TEXT,
            message_identity="TEACH-002",
        )
        self.assertFalse(assembled.ok)
        self.assertTrue(any("manager" in reason for reason in assembled.reasons))


if __name__ == "__main__":
    unittest.main()
