"""Stage A source-fact extraction schema. These tests do not hold evaluation answers."""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

SOURCE_TEXT = (
    "Identifier: TEACH-002\n"
    "From: Warehouse Staffing <staffing@localpilot.example>\n"
    "Sample Person (E-0001) will join as Sample Role in Sample Dept, part-time,\n"
    "beginning 2027-02-01. Pay is 10.00 USD per hour, weekly. No bonus stated.\n"
    "Manager: Sample Manager. Location: Sample Site. Status: sample status.\n"
)

FIELDS = [
    "name",
    "employee_id",
    "job_title",
    "department",
    "employment_type",
    "start_date",
    "salary",
    "hourly_rate",
    "compensation_basis",
    "currency",
    "pay_frequency",
    "bonus",
    "manager",
    "location",
    "onboarding_status",
    "source_email_identifier",
    "notes",
]


def sample_extraction(**overrides):
    facts = []
    present = {
        "name": ("Sample Person", "Sample Person (E-0001)"),
        "employee_id": ("E-0001", "E-0001"),
        "job_title": ("Sample Role", "Sample Role"),
        "department": ("Sample Dept", "Sample Dept"),
        "employment_type": ("part-time", "part-time"),
        "start_date": ("2027-02-01", "2027-02-01"),
        "hourly_rate": ("10.00", "10.00"),
        "compensation_basis": ("hourly", "per hour"),
        "currency": ("USD", "USD"),
        "pay_frequency": ("weekly", "weekly"),
        "manager": ("Sample Manager", "Sample Manager"),
        "location": ("Sample Site", "Sample Site"),
        "onboarding_status": ("sample status", "sample status"),
        "source_email_identifier": ("TEACH-002", "Identifier: TEACH-002"),
    }
    for field in FIELDS:
        if field in present:
            value, evidence = present[field]
            fact = {
                "field": field,
                "status": "present",
                "value": value,
                "evidence": evidence,
            }
            if field == "source_email_identifier":
                fact["provenance"] = {
                    "owner": "controller",
                    "source": "ingestion_metadata",
                    "origin": "message_identity",
                }
            facts.append(fact)
        elif field == "salary":
            facts.append(
                {
                    "field": field,
                    "status": "inapplicable",
                    "value": "",
                    "evidence": "Pay is 10.00 USD per hour",
                }
            )
        else:
            facts.append(
                {
                    "field": field,
                    "status": "missing",
                    "value": "",
                    "evidence": "No bonus stated." if field == "bonus" else "",
                }
            )
    payload = {
        "skill": "onboarding-register",
        "source": "teaching/TEACH-002.txt",
        "facts": facts,
    }
    payload.update(overrides)
    return payload


class ExtractionValidationTests(unittest.TestCase):
    def test_valid_extraction_is_accepted(self) -> None:
        from localpilot.extract import validate_extraction

        result = validate_extraction(
            sample_extraction(),
            source_text=SOURCE_TEXT,
            message_identity="TEACH-002",
        )
        self.assertTrue(result.ok, result.reasons)
        self.assertEqual(len(result.extraction["facts"]), 17)

    def test_present_missing_and_inapplicable_are_distinguished(self) -> None:
        from localpilot.extract import validate_extraction

        payload = sample_extraction()
        statuses = {item["field"]: item["status"] for item in payload["facts"]}
        self.assertEqual(statuses["hourly_rate"], "present")
        self.assertEqual(statuses["bonus"], "missing")
        self.assertEqual(statuses["salary"], "inapplicable")
        self.assertTrue(validate_extraction(payload, source_text=SOURCE_TEXT).ok)

    def test_present_fact_requires_source_evidence(self) -> None:
        from localpilot.extract import validate_extraction

        payload = sample_extraction()
        for item in payload["facts"]:
            if item["field"] == "manager":
                item["evidence"] = "not in the source"
        result = validate_extraction(payload, source_text=SOURCE_TEXT)
        self.assertFalse(result.ok)
        self.assertTrue(any("evidence" in reason.lower() for reason in result.reasons))

    def test_missing_schema_fields_are_rejected(self) -> None:
        from localpilot.extract import validate_extraction

        payload = sample_extraction()
        payload["facts"] = payload["facts"][:-1]
        result = validate_extraction(payload, source_text=SOURCE_TEXT)
        self.assertFalse(result.ok)

    def test_extracts_json_from_model_text(self) -> None:
        from localpilot.extract import extract_extraction

        text = "Facts follow:\n```json\n" + json.dumps(sample_extraction()) + "\n```\n"
        extracted = extract_extraction(text)
        self.assertEqual(extracted["skill"], "onboarding-register")
        self.assertEqual(len(extracted["facts"]), 17)

    def test_extraction_prompts_do_not_include_evaluation_answers(self) -> None:
        from localpilot.extract import EXTRACTION_PROMPT, extraction_schema_text

        blob = EXTRACTION_PROMPT + "\n" + extraction_schema_text()
        for secret in ("E-1408", "Inventory Clerk", "22.50", "Mei Chen", "Newark warehouse"):
            self.assertNotIn(secret, blob)


class ConsistencyTests(unittest.TestCase):
    def test_plan_must_match_extracted_present_and_blank_facts(self) -> None:
        from localpilot.extract import check_plan_consistency
        from test_plan import sample_plan

        plan = sample_plan()
        extraction = sample_extraction()
        # sample_plan uses planned-B values, not the extraction values.
        reasons = check_plan_consistency(plan, extraction)
        self.assertTrue(reasons)

        for cell, fact in zip(plan["cells"], extraction["facts"]):
            if cell["table_col"] == "A":
                cell["action"] = "preserve"
                cell["value"] = fact["value"]
            elif fact["status"] == "present":
                cell["action"] = "enter"
                cell["value"] = fact["value"]
            else:
                cell["action"] = "leave_blank"
                cell["value"] = ""
        self.assertEqual(check_plan_consistency(plan, extraction), [])


if __name__ == "__main__":
    unittest.main()
