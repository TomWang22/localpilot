"""Two-stage complete-record planning without mutation or evaluation answers."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from fakes import FakeApproval, FakeClock, FakeLease, FakeOpenClaw, FakeTurn
from test_extract import SOURCE_TEXT, sample_extraction
from test_plan import HEADERS
from localpilot.contract import TaskState
from localpilot.store import FileTaskStore


class FakeRegister:
    def __init__(self) -> None:
        self.headers = {chr(ord("A") + i): header for i, header in enumerate(HEADERS)}
        self.row = {chr(ord("A") + i): "" for i in range(17)}
        self.row["A"] = "Sample Person"

    def observe_headers(self) -> dict[str, str]:
        return dict(self.headers)

    def observe_row(self, table_row: str) -> dict[str, str]:
        if table_row != "3":
            raise AssertionError(table_row)
        return dict(self.row)


class FakeSource:
    def read_teaching(self) -> str:
        return SOURCE_TEXT

    def message_identity(self) -> str:
        return "TEACH-002"


class FakeExport:
    def export(self):
        raise AssertionError("Planning tests must not export.")


def consistent_plan(extraction=None):
    extraction = extraction or sample_extraction()
    cells = []
    for index, fact in enumerate(extraction["facts"]):
        col = chr(ord("A") + index)
        header = HEADERS[index]
        if col == "A":
            cells.append(
                {
                    "table_col": col,
                    "header": header,
                    "value": fact["value"],
                    "action": "preserve",
                }
            )
        elif fact["status"] == "present":
            cells.append(
                {
                    "table_col": col,
                    "header": header,
                    "value": fact["value"],
                    "action": "enter",
                }
            )
        else:
            cells.append(
                {
                    "table_col": col,
                    "header": header,
                    "value": "",
                    "action": "leave_blank",
                }
            )
    return {
        "skill": "onboarding-register",
        "source": "teaching/TEACH-002.txt",
        "window": "New-Hire-Onboarding-Register-WORKING",
        "table_row": "3",
        "cells": cells,
    }


READS = FakeTurn(
    visible_text="",
    stop_reason="toolUse",
    tool_calls=[
        {"name": "skills_read", "arguments": {"name": "onboarding-register"}, "outcome": "verified_success"},
        {"name": "read", "arguments": {"path": "teaching/TEACH-002.txt"}, "outcome": "verified_success"},
    ],
)


def make_planning(turns, *, lease=False, plan_only=True):
    from localpilot.staged import StagedRegisterController

    store = FileTaskStore(Path(tempfile.mkdtemp()))
    controller = StagedRegisterController(
        openclaw=FakeOpenClaw(turns),
        register=FakeRegister(),
        exporter=FakeExport(),
        lease=FakeLease(lease),
        approval=FakeApproval(True),
        clock=FakeClock(),
        store=store,
        evaluation={"headers": HEADERS, "row": {}},
        context_limit=16384,
        source=FakeSource(),
        plan_only=plan_only,
    )
    return controller, store


class PlanningStageTests(unittest.TestCase):
    def test_stage_a_then_stage_b_persists_consistent_plan_without_mutation(self) -> None:
        extraction = sample_extraction()
        plan = consistent_plan(extraction)
        controller, store = make_planning(
            [
                READS,
                FakeTurn(visible_text=json.dumps(extraction), stop_reason="stop"),
                FakeTurn(visible_text=json.dumps(plan), stop_reason="stop"),
            ]
        )
        controller.create()
        record = controller.start()
        loaded = store.load(controller.task_id)
        self.assertEqual(loaded.stage, "planned")
        self.assertIsNotNone(loaded.extraction)
        self.assertEqual(loaded.plan["skill"], "onboarding-register")
        self.assertNotEqual(record.state, TaskState.COMPLETED)
        self.assertFalse(any(call.get("name") == "desktop__act" for call in loaded.tool_calls))
        prompts = controller.openclaw.prompts
        self.assertIn("skills_read", prompts[0])
        self.assertIn("teaching/TEACH-002.txt", prompts[0])
        stage_b = prompts[-1]
        self.assertIn("employee ID", stage_b)
        self.assertIn("source email identifier", stage_b)
        self.assertIn("table_col", stage_b)
        self.assertIn("leave_blank", stage_b)
        self.assertIn("preserve", stage_b)
        self.assertIn('"field"', stage_b)
        for secret in ("E-1408", "Inventory Clerk", "22.50", "Mei Chen"):
            self.assertNotIn(secret, "\n".join(prompts))

    def test_invalid_stage_a_extraction_gets_one_repair_attempt(self) -> None:
        extraction = sample_extraction()
        bad = sample_extraction()
        bad["facts"][0]["evidence"] = "invented quotation"
        controller, store = make_planning(
            [
                READS,
                FakeTurn(visible_text=json.dumps(bad), stop_reason="stop"),
                FakeTurn(visible_text=json.dumps(extraction), stop_reason="stop"),
                FakeTurn(visible_text=json.dumps(consistent_plan(extraction)), stop_reason="stop"),
            ]
        )
        controller.create()
        record = controller.start()
        loaded = store.load(controller.task_id)
        self.assertEqual(loaded.stage, "planned")
        self.assertEqual(loaded.extract_repairs, 1)
        self.assertIn("schema", controller.openclaw.prompts[2].lower())
        self.assertNotEqual(record.state, TaskState.BLOCKED)

    def test_invalid_stage_b_schema_gets_one_repair_attempt(self) -> None:
        extraction = sample_extraction()
        bad = {"plan": {"table_row": "3", "headers": HEADERS, "data": {}}}
        good = consistent_plan(extraction)
        controller, store = make_planning(
            [
                READS,
                FakeTurn(visible_text=json.dumps(extraction), stop_reason="stop"),
                FakeTurn(visible_text=json.dumps(bad), stop_reason="stop"),
                FakeTurn(visible_text=json.dumps(good), stop_reason="stop"),
            ]
        )
        controller.create()
        record = controller.start()
        loaded = store.load(controller.task_id)
        self.assertEqual(loaded.stage, "planned")
        self.assertEqual(loaded.schema_repairs, 1)
        self.assertIn("schema", controller.openclaw.prompts[-1].lower())
        self.assertNotEqual(record.state, TaskState.BLOCKED)

    def test_second_invalid_stage_b_schema_blocks_without_persisting_plan(self) -> None:
        extraction = sample_extraction()
        bad = {"plan": {"table_row": "3"}}
        controller, store = make_planning(
            [
                READS,
                FakeTurn(visible_text=json.dumps(extraction), stop_reason="stop"),
                FakeTurn(visible_text=json.dumps(bad), stop_reason="stop"),
                FakeTurn(visible_text=json.dumps(bad), stop_reason="stop"),
            ]
        )
        controller.create()
        record = controller.start()
        self.assertEqual(record.state, TaskState.BLOCKED)
        self.assertIsNone(store.load(controller.task_id).plan)
        self.assertEqual(len(controller.openclaw.prompts), 4)

    def test_inconsistent_mapped_values_are_not_replaced_with_evaluation_answers(self) -> None:
        extraction = sample_extraction()
        plan = consistent_plan(extraction)
        plan["cells"][1]["value"] = "WRONG-ID"
        controller, store = make_planning(
            [
                READS,
                FakeTurn(visible_text=json.dumps(extraction), stop_reason="stop"),
                FakeTurn(visible_text=json.dumps(plan), stop_reason="stop"),
                FakeTurn(visible_text=json.dumps(plan), stop_reason="stop"),
            ]
        )
        controller.create()
        record = controller.start()
        loaded = store.load(controller.task_id)
        self.assertEqual(record.state, TaskState.BLOCKED)
        self.assertIsNone(loaded.plan)
        prompt = "\n".join(controller.openclaw.prompts)
        self.assertNotIn("E-1408", prompt)
        self.assertNotIn("WRONG-ID", json.dumps(loaded.extraction))

    def test_planning_only_does_not_require_mutation_lease(self) -> None:
        extraction = sample_extraction()
        controller, _ = make_planning(
            [
                READS,
                FakeTurn(visible_text=json.dumps(extraction), stop_reason="stop"),
                FakeTurn(visible_text=json.dumps(consistent_plan(extraction)), stop_reason="stop"),
            ],
            lease=False,
            plan_only=True,
        )
        controller.create()
        record = controller.start()
        self.assertEqual(record.stage, "planned")
        self.assertNotEqual(record.state, TaskState.BLOCKED)


class SemanticScoreTests(unittest.TestCase):
    def test_schema_validity_and_semantic_accuracy_are_reported_separately(self) -> None:
        from localpilot.evaluation import score_extraction, score_plan

        evaluation = json.loads(
            (Path(__file__).resolve().parent / "fixtures" / "teach-002-evaluation.json").read_text()
        )
        extraction = sample_extraction()
        plan = consistent_plan(extraction)
        extraction_score = score_extraction(extraction, evaluation)
        plan_score = score_plan(plan, evaluation)
        self.assertIn("schema_ok", extraction_score)
        self.assertIn("matched", extraction_score)
        self.assertIn("schema_ok", plan_score)
        self.assertFalse(extraction_score["accurate"])
        self.assertNotEqual(extraction_score["matched"], extraction_score["total"])


if __name__ == "__main__":
    unittest.main()
