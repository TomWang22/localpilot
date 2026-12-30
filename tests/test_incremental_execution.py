"""Controller-managed incremental GUI execution from a persisted canonical plan."""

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
from localpilot.store import FileTaskStore


class FakeRegister:
    def __init__(self) -> None:
        self.headers = {chr(ord("A") + i): header for i, header in enumerate(HEADERS)}
        self.row = {chr(ord("A") + i): "" for i in range(17)}
        self.row["A"] = "Felix Ortega"
        self.saved = False
        self.saved_row = None

    def observe_headers(self) -> dict[str, str]:
        return dict(self.headers)

    def observe_row(self, table_row: str) -> dict[str, str]:
        if table_row != "3":
            raise AssertionError(table_row)
        return dict(self.row)

    def read_saved_row(self) -> dict[str, str]:
        source = self.saved_row if self.saved_row is not None else self.row
        return {self.headers[col]: source.get(col, "") for col in self.headers}


class FakeExport:
    def __init__(self, register: FakeRegister) -> None:
        self.register = register
        self.calls = 0

    def export(self):
        from localpilot.save_export import ExportResult

        self.calls += 1
        self.register.saved = True
        if self.register.saved_row is None:
            self.register.saved_row = dict(self.register.row)
        return ExportResult(ok=True, path="working.xlsx", reason="")


class FakeSource:
    def read_teaching(self) -> str:
        return "Identifier: TEACH-002 Felix Ortega"

    def message_identity(self) -> str:
        return "TEACH-002"


def evaluation_for(plan):
    row = {}
    for cell in plan["cells"]:
        row[cell["header"]] = cell["value"]
    return {"headers": [cell["header"] for cell in plan["cells"]], "row": row}


def make_controller(turns, register=None, plan=None):
    from localpilot.staged import StagedRegisterController

    store = FileTaskStore(Path(tempfile.mkdtemp()))
    register = register or FakeRegister()
    plan = plan or sample_plan()
    controller = StagedRegisterController(
        openclaw=FakeOpenClaw(turns),
        register=register,
        exporter=FakeExport(register),
        lease=FakeLease(True),
        approval=FakeApproval(True),
        clock=FakeClock(),
        store=store,
        evaluation=evaluation_for(plan),
        source=FakeSource(),
        context_limit=16384,
    )
    controller.create()
    record = store.load(controller.task_id)
    record.plan = plan
    record.stage = "execute"
    record.extraction = {"facts": []}
    store.save(record)
    return controller, register, store


def fill_turn(col: str, value: str) -> FakeTurn:
    return FakeTurn(
        visible_text="",
        stop_reason="toolUse",
        tool_calls=[
            {
                "name": "desktop__enter_cell",
                "arguments": {
                    "table_row": "3",
                    "table_col": col,
                    "value": value,
                },
                "outcome": "verified_success",
                "mutating": True,
            },
        ],
    )


class PendingOperationTests(unittest.TestCase):
    def test_pending_operations_skip_preserved_and_required_blank_cells(self) -> None:
        from localpilot.execution import pending_enter_cells

        pending = pending_enter_cells(sample_plan(), checkpoints={})
        cols = [cell["table_col"] for cell in pending]
        self.assertEqual(cols[0], "B")
        self.assertNotIn("A", cols)
        self.assertNotIn("G", cols)
        self.assertNotIn("L", cols)
        self.assertNotIn("Q", cols)
        self.assertTrue(all(cell["action"] == "enter" for cell in pending))


class IncrementalPromptTests(unittest.TestCase):
    def test_execute_prompt_dispatches_one_bounded_cell_using_single_cell_pattern(self) -> None:
        controller, _, _ = make_controller(
            [
                FakeTurn(visible_text="I will start.", stop_reason="stop"),
                FakeTurn(visible_text="Still starting.", stop_reason="stop"),
            ]
        )
        controller.start()
        prompt = controller.openclaw.prompts[0]
        self.assertIn("table_col=B", prompt.replace(" ", ""))
        self.assertIn("planned-B", prompt)
        self.assertIn("desktop__enter_cell", prompt)
        self.assertNotIn("double_click", prompt)
        self.assertNotIn("do: type", prompt)
        self.assertNotIn("key: return", prompt)
        self.assertNotIn("Remaining cells: A, B, C", prompt)
        self.assertNotIn('"table_col": "C"', prompt)
        self.assertNotIn("E-1408", prompt)

    def test_required_blank_cells_are_checkpointed_without_an_entry_prompt(self) -> None:
        controller, _, store = make_controller(
            [
                FakeTurn(visible_text="unused", stop_reason="stop"),
                FakeTurn(visible_text="still unused", stop_reason="stop"),
            ]
        )
        controller.start()
        loaded = store.load(controller.task_id)
        self.assertEqual(loaded.checkpoints.get("G", {}).get("value"), "")
        self.assertEqual(loaded.checkpoints.get("L", {}).get("value"), "")
        self.assertEqual(loaded.checkpoints.get("Q", {}).get("value"), "")
        self.assertNotIn("table_col=G", controller.openclaw.prompts[0].replace(" ", ""))


class CheckpointAdvanceTests(unittest.TestCase):
    def test_verified_cell_is_checkpointed_and_next_cell_is_dispatched_automatically(self) -> None:
        register = FakeRegister()

        class FillingOpenClaw(FakeOpenClaw):
            def run_turn(self, prompt: str) -> FakeTurn:
                turn = super().run_turn(prompt)
                if "planned-B" in prompt:
                    register.row["B"] = "planned-B"
                return turn

        turns = [
            fill_turn("B", "planned-B"),
            FakeTurn(visible_text="stop after next prompt", stop_reason="stop"),
            FakeTurn(visible_text="second no-tool", stop_reason="stop"),
        ]
        controller, _, store = make_controller(turns, register=register)
        controller.openclaw = FillingOpenClaw(turns)
        record = controller.start()
        loaded = store.load(controller.task_id)
        self.assertEqual(loaded.checkpoints.get("B", {}).get("value"), "planned-B")
        self.assertGreaterEqual(len(controller.openclaw.prompts), 2)
        next_prompt = controller.openclaw.prompts[1]
        self.assertIn("table_col=C", next_prompt.replace(" ", ""))
        self.assertIn("planned-C", next_prompt)
        self.assertNotIn("planned-D", next_prompt)
        self.assertNotEqual(record.state, TaskState.COMPLETED)
        self.assertEqual(controller.exporter.calls, 0)

    def test_controller_does_not_write_cells_itself(self) -> None:
        register = FakeRegister()
        controller, _, _ = make_controller(
            [
                FakeTurn(visible_text="I will enter B.", stop_reason="stop"),
                FakeTurn(visible_text="Still intending to enter B.", stop_reason="stop"),
            ],
            register=register,
        )
        controller.start()
        self.assertEqual(register.row["B"], "")
        self.assertEqual(register.row["A"], "Felix Ortega")


class NoToolContinuationTests(unittest.TestCase):
    def test_one_corrective_continuation_is_allowed_when_no_mutation_occurred(self) -> None:
        turns = [
            FakeTurn(
                visible_text="Checking the config first. I'll read the teaching file.",
                stop_reason="stop",
            ),
            FakeTurn(visible_text="I will observe next.", stop_reason="stop"),
        ]
        controller, register, store = make_controller(turns)
        record = controller.start()
        self.assertEqual(len(controller.openclaw.prompts), 2)
        self.assertIn("no tool call", controller.openclaw.prompts[1].lower())
        self.assertIn("planned-B", controller.openclaw.prompts[1])
        self.assertEqual(register.row["B"], "")
        self.assertEqual(record.state, TaskState.BLOCKED)
        self.assertIn("no-tool", record.block_reason.lower())
        self.assertEqual(store.load(controller.task_id).prose_only_continuations, 1)

    def test_no_tool_response_after_observed_mutation_stops_without_retry(self) -> None:
        register = FakeRegister()

        class MutatingTextOpenClaw(FakeOpenClaw):
            def run_turn(self, prompt: str) -> FakeTurn:
                turn = super().run_turn(prompt)
                register.row["B"] = "planned-B"
                return turn

        turns = [FakeTurn(visible_text="Done.", stop_reason="stop")]
        controller, _, _ = make_controller(turns, register=register)
        controller.openclaw = MutatingTextOpenClaw(turns)
        record = controller.start()
        self.assertEqual(record.state, TaskState.BLOCKED)
        self.assertEqual(len(controller.openclaw.prompts), 1)
        self.assertTrue(
            "uncertain" in record.block_reason.lower()
            or "mutation" in record.block_reason.lower()
        )


class StopConditionTests(unittest.TestCase):
    def test_incorrect_committed_value_stops_execution(self) -> None:
        register = FakeRegister()

        class WrongFill(FakeOpenClaw):
            def run_turn(self, prompt: str) -> FakeTurn:
                turn = super().run_turn(prompt)
                register.row["B"] = "wrong-value"
                return turn

        turns = [fill_turn("B", "planned-B")]
        controller, _, store = make_controller(turns, register=register)
        controller.openclaw = WrongFill(turns)
        record = controller.start()
        self.assertEqual(record.state, TaskState.BLOCKED)
        self.assertNotIn("B", store.load(controller.task_id).checkpoints)
        self.assertEqual(controller.exporter.calls, 0)

    def test_unauthorized_change_outside_the_target_cell_stops_execution(self) -> None:
        register = FakeRegister()

        class ExtraFill(FakeOpenClaw):
            def run_turn(self, prompt: str) -> FakeTurn:
                turn = super().run_turn(prompt)
                register.row["B"] = "planned-B"
                register.row["C"] = "planned-C"
                return turn

        turns = [fill_turn("B", "planned-B")]
        controller, _, _ = make_controller(turns, register=register)
        controller.openclaw = ExtraFill(turns)
        record = controller.start()
        self.assertEqual(record.state, TaskState.BLOCKED)
        self.assertIn("unauthorized", record.block_reason.lower())

    def test_uncertain_mutation_is_not_retried(self) -> None:
        turns = [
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
        controller, _, _ = make_controller(turns)
        record = controller.start()
        self.assertEqual(record.state, TaskState.BLOCKED)
        self.assertTrue(record.unresolved_mutations)
        self.assertEqual(len(controller.openclaw.prompts), 1)


class CompletionExportTests(unittest.TestCase):
    def _complete_row(self, register: FakeRegister, plan: dict) -> None:
        for cell in plan["cells"]:
            register.row[cell["table_col"]] = cell["value"]

    def test_export_waits_until_the_entire_row_matches(self) -> None:
        plan = sample_plan()
        register = FakeRegister()
        controller, _, _ = make_controller(
            [
                FakeTurn(visible_text="not yet", stop_reason="stop"),
                FakeTurn(visible_text="still not yet", stop_reason="stop"),
            ],
            register=register,
            plan=plan,
        )
        controller.start()
        self.assertEqual(controller.exporter.calls, 0)

    def test_complete_row_is_exported_and_saved_workbook_is_verified(self) -> None:
        plan = sample_plan()
        register = FakeRegister()
        enter_cells = [cell for cell in plan["cells"] if cell["action"] == "enter"]
        turns = [fill_turn(cell["table_col"], cell["value"]) for cell in enter_cells]

        class SequentialFill(FakeOpenClaw):
            def run_turn(self, prompt: str) -> FakeTurn:
                turn = super().run_turn(prompt)
                for cell in enter_cells:
                    if cell["value"] in prompt and register.row[cell["table_col"]] == "":
                        register.row[cell["table_col"]] = cell["value"]
                        break
                return turn

        controller, _, store = make_controller(turns, register=register, plan=plan)
        controller.openclaw = SequentialFill(turns)
        record = controller.start()
        loaded = store.load(controller.task_id)
        self.assertEqual(record.state, TaskState.COMPLETED)
        self.assertEqual(controller.exporter.calls, 1)
        self.assertTrue(loaded.verification.passed)
        self.assertTrue(
            any(item.get("kind") == "saved_workbook" for item in loaded.verification.evidence)
        )
        self.assertEqual(register.saved_row["B"], "planned-B")
        self.assertEqual(register.row["A"], "Felix Ortega")
        self.assertEqual(register.row["G"], "")

    def test_saved_workbook_mismatch_blocks_after_export(self) -> None:
        plan = sample_plan()
        register = FakeRegister()
        enter_cells = [cell for cell in plan["cells"] if cell["action"] == "enter"]
        turns = [fill_turn(cell["table_col"], cell["value"]) for cell in enter_cells]

        class SequentialFill(FakeOpenClaw):
            def run_turn(self, prompt: str) -> FakeTurn:
                turn = super().run_turn(prompt)
                for cell in enter_cells:
                    if cell["value"] in prompt and register.row[cell["table_col"]] == "":
                        register.row[cell["table_col"]] = cell["value"]
                        break
                return turn

        controller, _, _ = make_controller(turns, register=register, plan=plan)
        controller.openclaw = SequentialFill(turns)
        original_export = controller.exporter.export

        def bad_export():
            result = original_export()
            register.saved_row = dict(register.row)
            register.saved_row["B"] = "disk-mismatch"
            return result

        controller.exporter.export = bad_export
        record = controller.start()
        self.assertEqual(record.state, TaskState.BLOCKED)
        self.assertEqual(controller.exporter.calls, 1)
        self.assertIn("workbook", record.block_reason.lower())


if __name__ == "__main__":
    unittest.main()
