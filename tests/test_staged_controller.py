"""Staged complete-record controller: plan, checkpoints, resume, and isolation."""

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
from test_plan import HEADERS, sample_plan
from localpilot.contract import TaskState
from localpilot.extract import FACT_FIELDS, HEADER_TO_FIELD
from localpilot.store import FileTaskStore


class FakeRegister:
    def __init__(self) -> None:
        self.headers = {chr(ord("A") + i): header for i, header in enumerate(HEADERS)}
        self.row = {chr(ord("A") + i): "" for i in range(17)}
        self.row["A"] = "Felix Ortega"
        self.saved = False
        self.observe_calls = 0

    def read_saved_row(self) -> dict[str, str]:
        return {self.headers[col]: self.row.get(col, "") for col in self.headers}

    def observe_headers(self) -> dict[str, str]:
        self.observe_calls += 1
        return dict(self.headers)

    def observe_row(self, table_row: str) -> dict[str, str]:
        self.observe_calls += 1
        if table_row != "3":
            raise AssertionError(table_row)
        return dict(self.row)

    def notes_visible(self) -> bool:
        return "Q" in self.row and True


class FakeExport:
    def __init__(self, register: FakeRegister) -> None:
        self.register = register
        self.calls = 0

    def export(self):
        from localpilot.save_export import ExportResult

        self.calls += 1
        self.register.saved = True
        return ExportResult(ok=True, path="working.xlsx", reason="")


class FakeSource:
    def read_teaching(self) -> str:
        values = ["Identifier: TEACH-002", "Felix Ortega"]
        for cell in sample_plan()["cells"]:
            if cell["value"]:
                values.append(cell["value"])
        return " ".join(values)

    def message_identity(self) -> str:
        return "planned-P"


def extraction_for_plan(plan=None):
    plan = plan or sample_plan()
    facts = []
    by_header = {cell["header"]: cell for cell in plan["cells"]}
    for field in FACT_FIELDS:
        header = next(name for name, mapped in HEADER_TO_FIELD.items() if mapped == field)
        cell = by_header[header]
        if cell["value"]:
            facts.append(
                {
                    "field": field,
                    "status": "present",
                    "value": cell["value"],
                    "evidence": cell["value"],
                }
            )
        else:
            facts.append(
                {
                    "field": field,
                    "status": "missing",
                    "value": "",
                    "evidence": "",
                }
            )
    return {
        "skill": "onboarding-register",
        "source": "teaching/TEACH-002.txt",
        "facts": facts,
    }


def planning_turns(plan_text=None):
    plan_text = PLAN_TEXT if plan_text is None else plan_text
    return [
        FakeTurn(
            visible_text="",
            stop_reason="toolUse",
            tool_calls=[
                {"name": "skills_read", "arguments": {"name": "onboarding-register"}, "outcome": "verified_success"},
                {"name": "read", "arguments": {"path": "teaching/TEACH-002.txt"}, "outcome": "verified_success"},
            ],
        ),
        FakeTurn(visible_text=json.dumps(extraction_for_plan()), stop_reason="stop"),
        FakeTurn(visible_text=plan_text, stop_reason="stop"),
    ]


def make_staged(turns, register=None, evaluation=None, approval=True):
    from localpilot.staged import StagedRegisterController

    store = FileTaskStore(Path(tempfile.mkdtemp()))
    register = register or FakeRegister()
    evaluation = evaluation or json.loads(
        (Path(__file__).resolve().parent / "fixtures" / "teach-002-evaluation.json").read_text()
    )
    controller = StagedRegisterController(
        openclaw=FakeOpenClaw(turns),
        register=register,
        exporter=FakeExport(register),
        lease=FakeLease(True),
        approval=FakeApproval(approval),
        clock=FakeClock(),
        store=store,
        evaluation=evaluation,
        source=FakeSource(),
        context_limit=16384,
    )
    return controller, register, store


PLAN_TEXT = "```json\n" + json.dumps(sample_plan()) + "\n```"


class StagedPlanTests(unittest.TestCase):
    def test_plan_stage_persists_validated_model_plan_without_evaluation_answers(self) -> None:
        turns = planning_turns() + [
            FakeTurn(visible_text="waiting", stop_reason="stop"),
            FakeTurn(visible_text="still waiting", stop_reason="stop"),
        ]
        controller, _, store = make_staged(turns)
        controller.create()
        record = controller.start()
        loaded = store.load(controller.task_id)
        self.assertIsNotNone(loaded.plan)
        self.assertEqual(loaded.plan["skill"], "onboarding-register")
        prompt = "\n".join(controller.openclaw.prompts)
        for secret in ("E-1408", "Inventory Clerk", "22.50", "Mei Chen"):
            self.assertNotIn(secret, prompt)
        self.assertNotEqual(record.state, TaskState.COMPLETED)

    def test_invalid_plan_is_rejected_and_not_persisted(self) -> None:
        bad = sample_plan()
        bad["cells"][1]["value"] = "=A1"
        controller, _, store = make_staged(
            planning_turns()[:2]
            + [
                FakeTurn(visible_text=json.dumps(bad), stop_reason="stop"),
                FakeTurn(visible_text=json.dumps(bad), stop_reason="stop"),
            ]
        )
        controller.create()
        record = controller.start()
        self.assertEqual(record.state, TaskState.BLOCKED)
        self.assertIsNone(store.load(controller.task_id).plan)


class CheckpointAndResumeTests(unittest.TestCase):
    def test_checkpoint_written_only_after_independent_observe(self) -> None:
        register = FakeRegister()

        class FillingOpenClaw(FakeOpenClaw):
            def run_turn(self, prompt: str) -> FakeTurn:
                turn = super().run_turn(prompt)
                if any(call.get("name") == "desktop__enter_cell" for call in turn.tool_calls):
                    register.row["B"] = "planned-B"
                return turn

        turns = planning_turns() + [
            FakeTurn(
                visible_text="",
                stop_reason="toolUse",
                tool_calls=[
                    {
                        "name": "desktop__enter_cell",
                        "arguments": {
                            "table_row": "3",
                            "table_col": "B",
                            "value": "planned-B",
                        },
                        "outcome": "verified_success",
                        "mutating": True,
                    }
                ],
            ),
            FakeTurn(visible_text="Need another turn.", stop_reason="stop"),
            FakeTurn(visible_text="Still need another turn.", stop_reason="stop"),
        ]
        controller, _, store = make_staged(turns, register=register)
        controller.openclaw = FillingOpenClaw(turns)
        controller.create()
        record = controller.start()
        loaded = store.load(controller.task_id)
        self.assertEqual(loaded.checkpoints.get("B", {}).get("value"), "planned-B")
        self.assertNotEqual(record.state, TaskState.COMPLETED)

    def test_resume_rechecks_committed_values_and_skips_completed_cells(self) -> None:
        register = FakeRegister()
        register.row["B"] = "planned-B"
        controller, _, store = make_staged(
            [
                FakeTurn(visible_text="Continue remaining cells.", stop_reason="stop"),
                FakeTurn(visible_text="Still continuing.", stop_reason="stop"),
            ],
            register=register,
        )
        controller.create()
        record = store.load(controller.task_id)
        record.plan = sample_plan()
        record.checkpoints = {"B": {"value": "planned-B", "table_row": "3"}}
        record.stage = "execute"
        store.save(record)
        resumed = controller.start()
        prompt = controller.openclaw.prompts[0]
        self.assertIn("table_col=C", prompt.replace(" ", ""))
        self.assertNotIn("planned-B", prompt)
        self.assertNotEqual(resumed.state, TaskState.COMPLETED)

    def test_resume_blocks_when_checkpointed_value_changed(self) -> None:
        register = FakeRegister()
        register.row["B"] = "changed"
        controller, _, store = make_staged([], register=register)
        controller.create()
        record = store.load(controller.task_id)
        record.plan = sample_plan()
        record.checkpoints = {"B": {"value": "planned-B", "table_row": "3"}}
        record.stage = "execute"
        store.save(record)
        resumed = controller.start()
        self.assertEqual(resumed.state, TaskState.BLOCKED)
        self.assertIn("checkpoint", resumed.block_reason.lower())

    def test_uncertain_mutation_is_not_replayed(self) -> None:
        controller, _, _ = make_staged(
            planning_turns()
            + [
                FakeTurn(
                    visible_text="",
                    stop_reason="toolUse",
                    tool_calls=[
                        {
                            "name": "desktop__enter_cell",
                            "arguments": {
                                "table_row": "3",
                                "table_col": "B",
                                "value": "planned-B",
                            },
                            "outcome": "unknown",
                            "mutating": True,
                        }
                    ],
                ),
                FakeTurn(visible_text="retry", stop_reason="stop"),
            ]
        )
        controller.create()
        record = controller.start()
        self.assertEqual(record.state, TaskState.BLOCKED)
        self.assertTrue(record.unresolved_mutations)
        self.assertEqual(len(controller.openclaw.prompts), 4)


class ContextContinuationTests(unittest.TestCase):
    def test_incomplete_tool_turn_continues_instead_of_blocking(self) -> None:
        turns = planning_turns() + [
            FakeTurn(
                visible_text="",
                stop_reason="stop",
                tool_calls=[
                    {
                        "name": "desktop__observe",
                        "arguments": {"rows": "3"},
                        "outcome": "verified_success",
                    }
                ],
            ),
            FakeTurn(visible_text="still working", stop_reason="stop"),
            FakeTurn(visible_text="still working after continuation", stop_reason="stop"),
        ]
        controller, _, _ = make_staged(turns)
        controller.create()
        record = controller.start()
        self.assertGreaterEqual(len(controller.openclaw.prompts), 4)
        self.assertNotEqual(record.state, TaskState.COMPLETED)

    def test_unobserved_column_does_not_finish_or_export(self) -> None:
        register = FakeRegister()
        plan = sample_plan()
        for cell in plan["cells"]:
            register.row[cell["table_col"]] = cell["value"]
        register.row.pop("Q")
        controller, _, store = make_staged(
            [
                FakeTurn(visible_text="No remaining cells.", stop_reason="stop"),
                FakeTurn(visible_text="Still no remaining cells.", stop_reason="stop"),
            ],
            register=register,
        )
        controller.create()
        record = store.load(controller.task_id)
        record.plan = plan
        record.extraction = extraction_for_plan(plan)
        record.stage = "execute"
        store.save(record)
        finished = controller.start()
        self.assertNotEqual(finished.state, TaskState.COMPLETED)
        self.assertEqual(controller.exporter.calls, 0)
        self.assertFalse(register.saved)
        self.assertNotIn("Q", finished.checkpoints)


if __name__ == "__main__":
    unittest.main()
