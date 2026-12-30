"""Generalized extraction and plan checks for one discovered source message."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from test_extract import FIELDS, SOURCE_TEXT, sample_extraction
from test_plan import HEADERS, sample_plan

HELD_OUT_SOURCE = (
    "Identifier: TASK-009\n"
    "Jordan Hale, ID NH-1001, is joining Support as Analyst, contractor,\n"
    "start 4 Mar 2027. Compensation: CAD 18.50 per hour, weekly.\n"
    "Manager Priya Shah. Ottawa.\n"
)
HELD_OUT_PATH = "sources/TASK-009.txt"


def held_out_extraction(**overrides):
    present = {
        "name": ("Jordan Hale", "Jordan Hale"),
        "employee_id": ("NH-1001", "NH-1001"),
        "job_title": ("Analyst", "Analyst"),
        "department": ("Support", "Support"),
        "employment_type": ("contractor", "contractor"),
        "start_date": ("2027-03-04", "start 4 Mar 2027"),
        "hourly_rate": ("18.50", "18.50"),
        "compensation_basis": ("hourly", "per hour"),
        "currency": ("CAD", "CAD"),
        "pay_frequency": ("weekly", "weekly"),
        "manager": ("Priya Shah", "Priya Shah"),
        "location": ("Ottawa", "Ottawa"),
        "source_email_identifier": ("TASK-009", "Identifier: TASK-009"),
    }
    facts = []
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
                    "evidence": "CAD 18.50 per hour",
                }
            )
        else:
            facts.append({"field": field, "status": "missing", "value": "", "evidence": ""})
    payload = {"skill": "onboarding-register", "source": HELD_OUT_PATH, "facts": facts}
    payload.update(overrides)
    return payload


def held_out_plan(**overrides):
    facts = {item["field"]: item for item in held_out_extraction()["facts"]}
    cells = []
    for index, header in enumerate(HEADERS):
        col = chr(ord("A") + index)
        field = {
            "name": "name",
            "employee ID": "employee_id",
            "job title": "job_title",
            "department": "department",
            "employment type": "employment_type",
            "start date": "start_date",
            "salary": "salary",
            "hourly rate": "hourly_rate",
            "compensation basis": "compensation_basis",
            "currency": "currency",
            "pay frequency": "pay_frequency",
            "bonus": "bonus",
            "manager": "manager",
            "location": "location",
            "onboarding status": "onboarding_status",
            "source email identifier": "source_email_identifier",
            "notes": "notes",
        }[header]
        fact = facts[field]
        if fact["status"] == "present":
            action = "enter"
            value = fact["value"]
        else:
            action = "leave_blank"
            value = ""
        cells.append({"table_col": col, "header": header, "value": value, "action": action})
    plan = {
        "skill": "onboarding-register",
        "source": HELD_OUT_PATH,
        "window": "Capability-Register 2",
        "table_row": "4",
        "operation": "insert",
        "cells": cells,
    }
    plan.update(overrides)
    return plan


class HeldOutExtractionTests(unittest.TestCase):
    def test_discovered_source_path_is_accepted(self) -> None:
        from localpilot.extract import assemble_extraction, validate_extraction

        payload = held_out_extraction()
        payload["facts"] = [
            item for item in payload["facts"] if item["field"] != "source_email_identifier"
        ]
        assembled = assemble_extraction(
            payload,
            source_text=HELD_OUT_SOURCE,
            message_identity="TASK-009",
            expected_source=HELD_OUT_PATH,
            require_value_grounding=True,
        )
        self.assertTrue(assembled.ok, assembled.reasons)
        validated = validate_extraction(
            assembled.extraction,
            source_text=HELD_OUT_SOURCE,
            message_identity="TASK-009",
            expected_source=HELD_OUT_PATH,
            require_value_grounding=True,
        )
        self.assertTrue(validated.ok, validated.reasons)

    def test_invented_extracted_value_is_rejected(self) -> None:
        from localpilot.extract import validate_extraction

        payload = held_out_extraction()
        for item in payload["facts"]:
            if item["field"] == "employee_id":
                item["value"] = "NH-9999"
                item["evidence"] = "ID NH-1001"
        result = validate_extraction(
            payload,
            source_text=HELD_OUT_SOURCE,
            message_identity="TASK-009",
            expected_source=HELD_OUT_PATH,
            require_value_grounding=True,
        )
        self.assertFalse(result.ok)
        self.assertTrue(any("employee_id" in reason for reason in result.reasons))

    def test_teaching_defaults_still_require_the_teaching_source(self) -> None:
        from localpilot.extract import validate_extraction

        result = validate_extraction(
            sample_extraction(),
            source_text=SOURCE_TEXT,
            message_identity="TEACH-002",
        )
        self.assertTrue(result.ok, result.reasons)


class HeldOutPlanTests(unittest.TestCase):
    def test_model_chosen_empty_row_insert_is_accepted(self) -> None:
        from localpilot.plan import validate_record_plan

        observed = {col: "" for col in "ABCDEFGHIJKLMNOPQ"}
        result = validate_record_plan(
            held_out_plan(),
            observed_headers=HEADERS,
            observed_row=observed,
            expected_source=HELD_OUT_PATH,
            expected_window="Capability-Register 2",
        )
        self.assertTrue(result.ok, result.reasons)

    def test_invented_plan_value_is_rejected(self) -> None:
        from localpilot.extract import check_record_plan_consistency

        plan = held_out_plan()
        plan["cells"][1]["value"] = "NH-9999"
        reasons = check_record_plan_consistency(
            plan,
            held_out_extraction(),
            observed_row={col: "" for col in "ABCDEFGHIJKLMNOPQ"},
        )
        self.assertTrue(reasons)

    def test_skip_plan_does_not_require_entering_extracted_facts(self) -> None:
        from localpilot.extract import check_record_plan_consistency
        from localpilot.plan import validate_record_plan

        plan = held_out_plan(operation="skip")
        for cell in plan["cells"]:
            cell["action"] = "leave_blank"
            cell["value"] = ""
        observed = {col: "" for col in "ABCDEFGHIJKLMNOPQ"}
        result = validate_record_plan(
            plan,
            observed_headers=HEADERS,
            observed_row=observed,
            expected_source=HELD_OUT_PATH,
            expected_window="Capability-Register 2",
        )
        self.assertTrue(result.ok, result.reasons)
        self.assertEqual(
            check_record_plan_consistency(plan, held_out_extraction(), observed_row=observed),
            [],
        )

    def test_correction_may_overwrite_an_occupied_cell_with_a_grounded_value(self) -> None:
        from localpilot.extract import check_record_plan_consistency
        from localpilot.plan import validate_record_plan

        plan = held_out_plan(operation="correct", table_row="2")
        observed = {col: "" for col in "ABCDEFGHIJKLMNOPQ"}
        observed["A"] = "Jordan Hale"
        observed["B"] = "NH-1001"
        observed["H"] = "17.00"
        for cell in plan["cells"]:
            col = cell["table_col"]
            if col == "H":
                cell["action"] = "enter"
                cell["value"] = "18.50"
            elif observed[col]:
                cell["action"] = "preserve"
                cell["value"] = observed[col]
            elif cell["action"] == "enter":
                cell["action"] = "leave_blank"
                cell["value"] = ""
        result = validate_record_plan(
            plan,
            observed_headers=HEADERS,
            observed_row=observed,
            expected_source=HELD_OUT_PATH,
            expected_window="Capability-Register 2",
        )
        self.assertTrue(result.ok, result.reasons)
        self.assertEqual(
            check_record_plan_consistency(plan, held_out_extraction(), observed_row=observed),
            [],
        )

    def test_teaching_plan_defaults_are_unchanged(self) -> None:
        from localpilot.plan import validate_plan

        result = validate_plan(
            sample_plan(),
            observed_headers=HEADERS,
            preserved_name="Felix Ortega",
        )
        self.assertTrue(result.ok, result.reasons)


if __name__ == "__main__":
    unittest.main()
