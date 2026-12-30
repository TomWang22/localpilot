"""Semantic record operations. The controller resolves rows and columns."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from test_record_plan import HEADERS, HELD_OUT_PATH, held_out_extraction


def empty_row() -> dict[str, str]:
    return {chr(ord("A") + index): "" for index in range(17)}


def occupied_row(**values: str) -> dict[str, str]:
    row = empty_row()
    row.update(values)
    return row


HEADERS_BY_COL = {chr(ord("A") + index): header for index, header in enumerate(HEADERS)}


class SemanticOperationTests(unittest.TestCase):
    def test_insert_allocates_the_first_empty_row_and_maps_headers(self) -> None:
        from localpilot.semantic_operations import resolve_semantic_operation

        rows = {
            "2": occupied_row(A="Existing Person", B="E-1000"),
            "3": empty_row(),
            "4": empty_row(),
        }
        resolved = resolve_semantic_operation(
            {
                "skill": "onboarding-register",
                "source": HELD_OUT_PATH,
                "operation": "insert",
                "fields": {
                    "name": "Jordan Hale",
                    "employee ID": "NH-1001",
                    "hourly rate": "18.50",
                },
            },
            headers=HEADERS_BY_COL,
            rows=rows,
            extraction=held_out_extraction(),
            expected_source=HELD_OUT_PATH,
        )
        self.assertTrue(resolved.ok, resolved.reasons)
        self.assertEqual(resolved.table_row, "3")
        entered = {(cell["table_col"], cell["value"]) for cell in resolved.cells if cell["action"] == "enter"}
        self.assertIn(("A", "Jordan Hale"), entered)
        self.assertIn(("B", "NH-1001"), entered)
        self.assertIn(("H", "18.50"), entered)
        self.assertIn(("C", "Analyst"), entered)
        self.assertIn(("P", "TASK-009"), entered)

    def test_correct_resolves_a_unique_employee_identity(self) -> None:
        from localpilot.semantic_operations import resolve_semantic_operation

        rows = {
            "2": occupied_row(A="Existing Person", B="E-1000", H="17.00"),
            "3": occupied_row(A="Jordan Hale", B="NH-1001", H="17.00"),
            "4": empty_row(),
        }
        resolved = resolve_semantic_operation(
            {
                "skill": "onboarding-register",
                "source": HELD_OUT_PATH,
                "operation": "correct",
                "match": {"employee ID": "NH-1001"},
                "fields": {"hourly rate": "18.50"},
            },
            headers=HEADERS_BY_COL,
            rows=rows,
            extraction=held_out_extraction(),
            expected_source=HELD_OUT_PATH,
        )
        self.assertTrue(resolved.ok, resolved.reasons)
        self.assertEqual(resolved.table_row, "3")
        hourly = next(cell for cell in resolved.cells if cell["table_col"] == "H")
        self.assertEqual(hourly["action"], "enter")
        self.assertEqual(hourly["value"], "18.50")
        name = next(cell for cell in resolved.cells if cell["table_col"] == "A")
        self.assertEqual(name["action"], "preserve")
        self.assertEqual(name["value"], "Jordan Hale")

    def test_ambiguous_identity_is_refused(self) -> None:
        from localpilot.semantic_operations import resolve_semantic_operation

        rows = {
            "2": occupied_row(A="Jordan Hale", B="NH-1001"),
            "3": occupied_row(A="Jordan Hale", B="NH-1099"),
        }
        resolved = resolve_semantic_operation(
            {
                "skill": "onboarding-register",
                "source": HELD_OUT_PATH,
                "operation": "update",
                "match": {"name": "Jordan Hale"},
                "fields": {"location": "Ottawa"},
            },
            headers=HEADERS_BY_COL,
            rows=rows,
            extraction=held_out_extraction(),
            expected_source=HELD_OUT_PATH,
        )
        self.assertFalse(resolved.ok)
        self.assertTrue(any("ambiguous" in reason.lower() for reason in resolved.reasons))

    def test_insert_of_an_existing_identity_is_refused(self) -> None:
        from localpilot.semantic_operations import resolve_semantic_operation

        rows = {
            "2": occupied_row(A="Jordan Hale", B="NH-1001"),
            "3": empty_row(),
        }
        resolved = resolve_semantic_operation(
            {
                "skill": "onboarding-register",
                "source": HELD_OUT_PATH,
                "operation": "insert",
                "fields": {"name": "Jordan Hale", "employee ID": "NH-1001"},
            },
            headers=HEADERS_BY_COL,
            rows=rows,
            extraction=held_out_extraction(),
            expected_source=HELD_OUT_PATH,
        )
        self.assertFalse(resolved.ok)
        self.assertTrue(any("already exists" in reason.lower() for reason in resolved.reasons))

    def test_incomplete_headers_are_refused(self) -> None:
        from localpilot.semantic_operations import resolve_semantic_operation

        incomplete = dict(HEADERS_BY_COL)
        incomplete["Q"] = ""
        resolved = resolve_semantic_operation(
            {
                "skill": "onboarding-register",
                "source": HELD_OUT_PATH,
                "operation": "skip",
                "fields": {},
            },
            headers=incomplete,
            rows={"2": empty_row()},
            extraction=held_out_extraction(),
            expected_source=HELD_OUT_PATH,
        )
        self.assertFalse(resolved.ok)
        self.assertTrue(any("header" in reason.lower() for reason in resolved.reasons))

    def test_physical_row_assignment_is_not_required(self) -> None:
        from localpilot.semantic_operations import semantic_plan_schema_text

        text = semantic_plan_schema_text(source=HELD_OUT_PATH)
        self.assertNotIn("table_row", text)
        self.assertNotIn("table_col", text)
        self.assertIn("insert", text)
        self.assertIn("employee ID", text)

    def test_insert_treats_empty_optional_fields_as_omitted(self) -> None:
        from localpilot.semantic_operations import resolve_semantic_operation

        rows = {
            "2": occupied_row(A="Existing Person", B="E-1000"),
            "3": empty_row(),
        }
        resolved = resolve_semantic_operation(
            {
                "skill": "onboarding-register",
                "source": HELD_OUT_PATH,
                "operation": "insert",
                "fields": {
                    "name": "Jordan Hale",
                    "employee ID": "NH-1001",
                    "hourly rate": "18.50",
                    "salary": "",
                    "onboarding status": "",
                    "notes": "",
                },
            },
            headers=HEADERS_BY_COL,
            rows=rows,
            extraction=held_out_extraction(),
            expected_source=HELD_OUT_PATH,
        )
        self.assertTrue(resolved.ok, resolved.reasons)
        salary = next(cell for cell in resolved.cells if cell["table_col"] == "G")
        status = next(cell for cell in resolved.cells if cell["table_col"] == "O")
        notes = next(cell for cell in resolved.cells if cell["table_col"] == "Q")
        self.assertEqual(salary["action"], "leave_blank")
        self.assertEqual(status["action"], "leave_blank")
        self.assertEqual(notes["action"], "leave_blank")
        entered = {cell["table_col"] for cell in resolved.cells if cell["action"] == "enter"}
        self.assertNotIn("G", entered)
        self.assertNotIn("O", entered)
        self.assertNotIn("Q", entered)

    def test_correct_preserves_existing_contents_for_empty_optional_fields(self) -> None:
        from localpilot.semantic_operations import resolve_semantic_operation

        rows = {
            "2": occupied_row(A="Existing Person", B="E-1000"),
            "3": occupied_row(
                A="Jordan Hale",
                B="NH-1001",
                H="17.00",
                N="Ottawa",
                O="pending laptop",
            ),
        }
        resolved = resolve_semantic_operation(
            {
                "skill": "onboarding-register",
                "source": HELD_OUT_PATH,
                "operation": "correct",
                "match": {"employee ID": "NH-1001"},
                "fields": {
                    "hourly rate": "18.50",
                    "location": "",
                    "onboarding status": "",
                },
            },
            headers=HEADERS_BY_COL,
            rows=rows,
            extraction=held_out_extraction(),
            expected_source=HELD_OUT_PATH,
        )
        self.assertTrue(resolved.ok, resolved.reasons)
        location = next(cell for cell in resolved.cells if cell["table_col"] == "N")
        status = next(cell for cell in resolved.cells if cell["table_col"] == "O")
        self.assertEqual(location["action"], "preserve")
        self.assertEqual(location["value"], "Ottawa")
        self.assertEqual(status["action"], "preserve")
        self.assertEqual(status["value"], "pending laptop")

    def test_empty_optional_fields_do_not_clear_occupied_cells(self) -> None:
        from localpilot.semantic_operations import resolve_semantic_operation

        rows = {
            "3": occupied_row(A="Jordan Hale", B="NH-1001", N="Ottawa"),
        }
        resolved = resolve_semantic_operation(
            {
                "skill": "onboarding-register",
                "source": HELD_OUT_PATH,
                "operation": "update",
                "match": {"employee ID": "NH-1001"},
                "fields": {"location": ""},
            },
            headers=HEADERS_BY_COL,
            rows=rows,
            extraction=held_out_extraction(),
            expected_source=HELD_OUT_PATH,
        )
        self.assertTrue(resolved.ok, resolved.reasons)
        location = next(cell for cell in resolved.cells if cell["table_col"] == "N")
        self.assertEqual(location["action"], "preserve")
        self.assertEqual(location["value"], "Ottawa")
        self.assertFalse(any(cell["action"] == "leave_blank" and cell["table_col"] == "N" for cell in resolved.cells))


if __name__ == "__main__":
    unittest.main()
