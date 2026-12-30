"""Structured plan validation for a complete onboarding-register row."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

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


def sample_plan(**overrides):
    cells = []
    for index, header in enumerate(HEADERS):
        col = chr(ord("A") + index)
        if col == "A":
            cells.append(
                {
                    "table_col": "A",
                    "header": header,
                    "value": "Felix Ortega",
                    "action": "preserve",
                }
            )
        elif header in {"salary", "bonus", "notes"}:
            cells.append(
                {
                    "table_col": col,
                    "header": header,
                    "value": "",
                    "action": "leave_blank",
                }
            )
        else:
            cells.append(
                {
                    "table_col": col,
                    "header": header,
                    "value": f"planned-{col}",
                    "action": "enter",
                }
            )
    plan = {
        "skill": "onboarding-register",
        "source": "teaching/TEACH-002.txt",
        "window": "New-Hire-Onboarding-Register-WORKING",
        "table_row": "3",
        "cells": cells,
    }
    plan.update(overrides)
    return plan


class PlanValidationTests(unittest.TestCase):
    def test_valid_plan_is_accepted(self) -> None:
        from localpilot.plan import validate_plan

        result = validate_plan(
            sample_plan(),
            observed_headers=HEADERS,
            preserved_name="Felix Ortega",
        )
        self.assertTrue(result.ok)
        self.assertEqual(result.plan["table_row"], "3")
        self.assertEqual(len(result.plan["cells"]), 17)

    def test_formula_and_control_characters_are_rejected(self) -> None:
        from localpilot.plan import validate_plan

        formula = sample_plan()
        formula["cells"][1]["value"] = "=SUM(A1)"
        control = sample_plan()
        control["cells"][2]["value"] = "Clerk\nOps"
        self.assertFalse(
            validate_plan(formula, observed_headers=HEADERS, preserved_name="Felix Ortega").ok
        )
        self.assertFalse(
            validate_plan(control, observed_headers=HEADERS, preserved_name="Felix Ortega").ok
        )

    def test_wrong_headers_row_or_preserved_name_are_rejected(self) -> None:
        from localpilot.plan import validate_plan

        bad_header = sample_plan()
        bad_header["cells"][1]["header"] = "Employee ID"
        bad_row = sample_plan(table_row="2")
        bad_name = sample_plan()
        bad_name["cells"][0]["value"] = "Someone Else"
        self.assertFalse(
            validate_plan(bad_header, observed_headers=HEADERS, preserved_name="Felix Ortega").ok
        )
        self.assertFalse(
            validate_plan(bad_row, observed_headers=HEADERS, preserved_name="Felix Ortega").ok
        )
        self.assertFalse(
            validate_plan(bad_name, observed_headers=HEADERS, preserved_name="Felix Ortega").ok
        )

    def test_extracts_json_plan_from_model_text(self) -> None:
        from localpilot.plan import extract_plan

        text = "Plan follows:\n```json\n" + __import__("json").dumps(sample_plan()) + "\n```\n"
        extracted = extract_plan(text)
        self.assertEqual(extracted["skill"], "onboarding-register")
        self.assertEqual(len(extracted["cells"]), 17)


class EvaluationIsolationTests(unittest.TestCase):
    def test_evaluation_loader_is_separate_from_plan_validation(self) -> None:
        from localpilot.evaluation import load_evaluation
        from localpilot.plan import validate_plan

        path = Path(__file__).resolve().parent / "fixtures" / "teach-002-evaluation.json"
        evaluation = load_evaluation(path)
        self.assertEqual(evaluation["source"], "TEACH-002")
        self.assertIn("hourly rate", evaluation["row"])
        result = validate_plan(
            sample_plan(),
            observed_headers=HEADERS,
            preserved_name="Felix Ortega",
        )
        self.assertTrue(result.ok)
        self.assertNotEqual(result.plan["cells"][7]["value"], evaluation["row"]["hourly rate"])


if __name__ == "__main__":
    unittest.main()
