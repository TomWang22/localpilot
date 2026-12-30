"""Equivalent hourly-rate source representations remain grounded."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))


SOURCE = (
    "Identifier: TASK-011\n"
    "Riley Chen starts Monday. Rate: 28.00 USD/hour, paid weekly.\n"
)


class HourlyGroundingTests(unittest.TestCase):
    def test_usd_per_hour_supports_hourly_basis(self) -> None:
        from localpilot.extract import compensation_evidence_supports, value_supported_by_source

        evidence = "Rate: 28.00 USD/hour, paid weekly."
        self.assertTrue(compensation_evidence_supports("hourly", evidence))
        self.assertTrue(value_supported_by_source("compensation_basis", "hourly", evidence, SOURCE))

    def test_fabricated_hourly_basis_without_source_evidence_is_rejected(self) -> None:
        from localpilot.extract import validate_extraction

        facts = []
        fields = [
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
        for field in fields:
            fact = {"field": field, "status": "missing", "value": "", "evidence": ""}
            if field == "compensation_basis":
                fact = {
                    "field": field,
                    "status": "present",
                    "value": "hourly",
                    "evidence": "Rate: 28.00 USD/hour, paid weekly.",
                }
            if field == "hourly_rate":
                fact = {
                    "field": field,
                    "status": "present",
                    "value": "31.00",
                    "evidence": "Rate: 28.00 USD/hour, paid weekly.",
                }
            if field == "source_email_identifier":
                fact = {
                    "field": field,
                    "status": "present",
                    "value": "TASK-011",
                    "evidence": "",
                    "provenance": {
                        "owner": "controller",
                        "source": "ingestion_metadata",
                        "origin": "message_identity",
                    },
                }
            facts.append(fact)
        result = validate_extraction(
            {"skill": "onboarding-register", "source": "sources/TASK-011.txt", "facts": facts},
            source_text=SOURCE,
            message_identity="TASK-011",
            expected_source="sources/TASK-011.txt",
            require_value_grounding=True,
        )
        self.assertFalse(result.ok)
        self.assertTrue(any("hourly_rate" in reason for reason in result.reasons))


if __name__ == "__main__":
    unittest.main()
