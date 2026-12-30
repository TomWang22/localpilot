"""Compound GUI cell-entry transaction and complete-record continuation coverage."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from fakes import FakeOpenClaw, FakeTurn
from test_incremental_execution import FakeRegister, make_controller
from localpilot.contract import TaskState
from localpilot.execution import cell_values_match
from localpilot.register import parse_observation_row


TARGET = {
    "action": "enter",
    "header": "employee ID",
    "table_col": "B",
    "table_row": "3",
    "value": "E-1408",
}


def observation(
    *,
    observation_id: str,
    committed: str = "",
    editor_open: bool = False,
    editor_text: str = "",
    editor_col: str = "B",
) -> str:
    b_value = "Is Editing" if editor_open and editor_col == "B" else (committed or "(no text)")
    if b_value != "(no text)" and b_value != "Is Editing":
        b_line = f'  element_id=38 AXCell "{b_value}" table_row=3 table_col=B'
    elif b_value == "Is Editing":
        b_line = '  element_id=38 AXCell "Is Editing" table_row=3 table_col=B selected'
    else:
        b_line = "  element_id=38 AXCell (no text) table_row=3 table_col=B"
    lines = [
        "operation_id: op-obs",
        "outcome: verified_success",
        f"observation: {observation_id}",
        '  element_id=37 AXCell "Felix Ortega" table_row=3 table_col=A',
        b_line,
        "  element_id=39 AXCell (no text) table_row=3 table_col=C",
    ]
    if editor_open:
        lines.insert(3, f"Inline editor open in cell table_row=3 table_col={editor_col}.")
        if editor_text:
            lines.append(
                f'   element_id=40 AXTextArea "{editor_text}" table_row=3 table_col={editor_col} selected'
            )
        else:
            lines.append(
                f"   element_id=40 AXTextArea (no text) table_row=3 table_col={editor_col} selected"
            )
    return "\n".join(lines) + "\n"


class FakeGui:
    def __init__(
        self,
        *,
        committed: str = "",
        editor_open: bool = False,
        editor_text: str = "",
        editor_col: str = "B",
        editor_owned: bool = False,
    ) -> None:
        self.committed = committed
        self.editor_open = editor_open
        self.editor_text = editor_text
        self.editor_col = editor_col
        self.editor_owned = editor_owned
        self.calls: list[tuple[str, dict]] = []
        self.observation_n = 0
        self.fail_next: dict[str, str] = {}
        self.skip_effect: set[str] = set()

    def _obs_id(self) -> str:
        self.observation_n += 1
        return f"s{self.observation_n:08d}"

    def handle(self, name: str, arguments: dict) -> str:
        self.calls.append((name, dict(arguments)))
        if name == "observe":
            return observation(
                observation_id=self._obs_id(),
                committed=self.committed,
                editor_open=self.editor_open,
                editor_text=self.editor_text,
                editor_col=self.editor_col,
            )
        do = str(arguments.get("do") or "")
        if do in {"type", "key"} and not self.editor_owned:
            return (
                "operation_id: op-unowned\n"
                "outcome: not_started\n"
                "Open this element with double_click first.\n"
            )
        forced = self.fail_next.pop(do, "")
        if forced:
            if do not in self.skip_effect:
                self._apply(do, arguments)
            return forced
        self._apply(do, arguments)
        return f"operation_id: op-{do}\noutcome: verified_success\n{do} dispatched: yes\n"

    def _apply(self, do: str, arguments: dict) -> None:
        if do == "double_click":
            self.editor_open = True
            self.editor_owned = True
            self.editor_col = str(arguments.get("table_col") or "B")
            self.editor_text = self.committed
            return
        if do == "type":
            self.editor_text = str(arguments.get("text") or "")
            return
        if do == "key" and str(arguments.get("key") or "") == "cmd+a":
            return
        if do == "key" and str(arguments.get("key") or "") == "return":
            if self.editor_open:
                self.committed = self.editor_text
                self.editor_open = False
                self.editor_owned = False
                self.editor_text = ""


def make_transaction(gui=None, target=None, editor_owned=False):
    from localpilot.enter_cell import CellEnterTransaction

    return CellEnterTransaction(
        gui or FakeGui(),
        target or dict(TARGET),
        editor_owned=editor_owned,
    )


def dispatched_actions(gui: FakeGui) -> list[str]:
    actions = []
    for name, args in gui.calls:
        if name != "act":
            continue
        if args.get("do") == "key":
            actions.append(f"key:{args.get('key')}")
        else:
            actions.append(str(args.get("do") or ""))
    return actions


class AppendGui(FakeGui):
    """Occupied Numbers editors insert typed text unless the existing content is selected."""

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.selected_all = False
        self.type_plan: list[str] = []

    def _apply(self, do: str, arguments: dict) -> None:
        if do == "double_click":
            super()._apply(do, arguments)
            self.selected_all = False
            return
        if do == "key" and str(arguments.get("key") or "") == "cmd+a":
            self.selected_all = True
            return
        if do == "type":
            text = str(arguments.get("text") or "")
            planned = self.type_plan.pop(0) if self.type_plan else "replace_or_append"
            if planned == "prefix":
                self.editor_text = text[:7]
                self.selected_all = False
                return
            if self.selected_all or not self.editor_text:
                self.editor_text = text
            else:
                self.editor_text = self.editor_text + text
            self.selected_all = False
            return
        super()._apply(do, arguments)


class EnterCellTransactionTests(unittest.TestCase):
    def test_closed_empty_cell_runs_the_verified_gui_sequence(self) -> None:
        gui = FakeGui()
        reply = make_transaction(gui).enter_cell(
            {"table_row": "3", "table_col": "B", "value": "E-1408"}
        )
        self.assertIn("outcome: verified_success", reply)
        self.assertIn("committed: yes", reply)
        self.assertIn("editor: closed", reply)
        self.assertEqual(gui.committed, "E-1408")
        self.assertFalse(gui.editor_open)
        self.assertEqual(
            dispatched_actions(gui),
            ["double_click", "type", "key:return"],
        )
        self.assertGreaterEqual(len([name for name, _ in gui.calls if name == "observe"]), 4)

    def test_unowned_open_editor_does_not_attempt_return(self) -> None:
        gui = FakeGui(editor_open=True, editor_text="E-1408", editor_owned=False)
        reply = make_transaction(gui).enter_cell(
            {"table_row": "3", "table_col": "B", "value": "E-1408"}
        )
        self.assertIn("outcome: not_started", reply)
        self.assertIn("committed: no", reply)
        self.assertIn("editor: open", reply)
        self.assertEqual(gui.committed, "")
        self.assertTrue(gui.editor_open)
        self.assertEqual(gui.editor_text, "E-1408")
        self.assertEqual(dispatched_actions(gui), [])
        self.assertNotIn("key:return", dispatched_actions(gui))

    def test_owned_open_editor_with_intended_text_resumes_without_retyping(self) -> None:
        gui = FakeGui(editor_open=True, editor_text="E-1408", editor_owned=True)
        reply = make_transaction(gui, editor_owned=True).enter_cell(
            {"table_row": "3", "table_col": "B", "value": "E-1408"}
        )
        self.assertIn("outcome: verified_success", reply)
        self.assertEqual(gui.committed, "E-1408")
        self.assertFalse(gui.editor_open)
        self.assertEqual(dispatched_actions(gui), ["key:return"])
        self.assertNotIn("type", dispatched_actions(gui))
        self.assertNotIn("double_click", dispatched_actions(gui))

    def test_owned_open_empty_editor_types_without_opening_again(self) -> None:
        gui = FakeGui(editor_open=True, editor_text="", editor_owned=True)
        reply = make_transaction(gui, editor_owned=True).enter_cell(
            {"table_row": "3", "table_col": "B", "value": "E-1408"}
        )
        self.assertIn("outcome: verified_success", reply)
        self.assertEqual(dispatched_actions(gui), ["type", "key:return"])

    def test_mismatched_editor_text_is_not_committed(self) -> None:
        gui = FakeGui(editor_open=True, editor_text="WRONG", editor_owned=True)
        reply = make_transaction(gui, editor_owned=True).enter_cell(
            {"table_row": "3", "table_col": "B", "value": "E-1408"}
        )
        self.assertIn("outcome: not_started", reply)
        self.assertEqual(gui.committed, "")
        self.assertTrue(gui.editor_open)
        self.assertEqual(dispatched_actions(gui), [])

    def test_already_committed_matching_value_does_not_mutate(self) -> None:
        gui = FakeGui(committed="E-1408")
        reply = make_transaction(gui).enter_cell(
            {"table_row": "3", "table_col": "B", "value": "E-1408"}
        )
        self.assertIn("outcome: verified_success", reply)
        self.assertEqual(dispatched_actions(gui), [])

    def test_formula_value_is_refused_before_dispatch(self) -> None:
        gui = FakeGui()
        target = dict(TARGET)
        target["value"] = "=A1"
        reply = make_transaction(gui, target).enter_cell(
            {"table_row": "3", "table_col": "B", "value": "=A1"}
        )
        self.assertIn("outcome: not_started", reply)
        self.assertEqual(dispatched_actions(gui), [])

    def test_wrong_cell_or_value_is_refused_before_dispatch(self) -> None:
        gui = FakeGui()
        reply = make_transaction(gui).enter_cell(
            {"table_row": "3", "table_col": "C", "value": "E-1408"}
        )
        self.assertIn("outcome: not_started", reply)
        self.assertEqual(dispatched_actions(gui), [])
        reply = make_transaction(gui).enter_cell(
            {"table_row": "3", "table_col": "B", "value": "OTHER"}
        )
        self.assertIn("outcome: not_started", reply)
        self.assertEqual(dispatched_actions(gui), [])

    def test_dispatched_unverified_return_is_not_replayed_and_succeeds_after_readback(self) -> None:
        gui = FakeGui(editor_open=True, editor_text="E-1408", editor_owned=True)
        gui.fail_next["key"] = "outcome: dispatched_unverified\nkey dispatched: yes\n"
        reply = make_transaction(gui, editor_owned=True).enter_cell(
            {"table_row": "3", "table_col": "B", "value": "E-1408"}
        )
        self.assertIn("outcome: verified_success", reply)
        self.assertEqual(dispatched_actions(gui).count("key:return"), 1)
        self.assertEqual(gui.committed, "E-1408")
        self.assertFalse(gui.editor_open)

    def test_dispatched_unverified_return_without_commit_is_not_blindly_replayed(self) -> None:
        gui = FakeGui(editor_open=True, editor_text="E-1408", editor_owned=True)
        gui.fail_next["key"] = "outcome: dispatched_unverified\nkey dispatched: yes\n"
        gui.skip_effect.add("key")
        reply = make_transaction(gui, editor_owned=True).enter_cell(
            {"table_row": "3", "table_col": "B", "value": "E-1408"}
        )
        self.assertIn("outcome: dispatched_unverified", reply)
        self.assertEqual(dispatched_actions(gui).count("key:return"), 1)
        self.assertTrue(gui.editor_open)
        self.assertEqual(gui.committed, "")

    def test_occupied_overwrite_selects_all_before_typing_the_replacement(self) -> None:
        gui = AppendGui(committed="72000")
        target = {
            "action": "enter",
            "table_col": "B",
            "table_row": "3",
            "value": "74500",
            "allow_overwrite": True,
        }
        reply = make_transaction(gui, target).enter_cell(
            {"table_row": "3", "table_col": "B", "value": "74500"}
        )
        self.assertIn("outcome: verified_success", reply)
        self.assertEqual(gui.committed, "74500")
        self.assertEqual(
            dispatched_actions(gui),
            ["double_click", "key:cmd+a", "type", "key:return"],
        )

    def test_occupied_overwrite_does_not_commit_concatenated_editor_text(self) -> None:
        gui = AppendGui(committed="72000")
        target = {
            "action": "enter",
            "table_col": "B",
            "table_row": "3",
            "value": "74500",
            "allow_overwrite": True,
        }
        reply = make_transaction(gui, target).enter_cell(
            {"table_row": "3", "table_col": "B", "value": "74500"}
        )
        self.assertNotEqual(gui.committed, "7200074500")
        self.assertNotIn("7200074500", reply)
        self.assertEqual(gui.committed, "74500")

    def test_incomplete_type_recovers_the_remaining_suffix_within_the_same_lease(self) -> None:
        gui = AppendGui(committed="EVAL-003")
        gui.type_plan = ["prefix", "replace_or_append"]
        target = {
            "action": "enter",
            "table_col": "B",
            "table_row": "3",
            "value": "EVAL-001",
            "allow_overwrite": True,
        }
        original_handle = gui.handle

        def handle(name: str, arguments: dict) -> str:
            if name == "act" and arguments.get("do") == "type" and gui.type_plan[:1] == ["replace_or_append"] and gui.editor_text == "EVAL-00":
                gui.calls.append((name, dict(arguments)))
                gui.editor_text = gui.editor_text + str(arguments.get("text") or "")
                gui.type_plan.pop(0)
                return "operation_id: op-type\noutcome: verified_success\ntype dispatched: yes\n"
            reply = original_handle(name, arguments)
            if name == "act" and arguments.get("do") == "type" and gui.editor_text == "EVAL-00":
                return (
                    "operation_id: op-type\n"
                    "outcome: unknown\n"
                    "type failed: type_text incomplete: delivered 7 of 8 character(s)\n"
                )
            return reply

        gui.handle = handle  # type: ignore[method-assign]
        reply = make_transaction(gui, target).enter_cell(
            {"table_row": "3", "table_col": "B", "value": "EVAL-001"}
        )
        self.assertIn("outcome: verified_success", reply)
        self.assertEqual(gui.committed, "EVAL-001")
        self.assertGreaterEqual(dispatched_actions(gui).count("type"), 2)
        self.assertEqual(dispatched_actions(gui)[-1], "key:return")

    def test_empty_insert_does_not_require_select_all(self) -> None:
        gui = FakeGui()
        reply = make_transaction(gui).enter_cell(
            {"table_row": "3", "table_col": "B", "value": "E-1408"}
        )
        self.assertIn("outcome: verified_success", reply)
        self.assertNotIn("key:cmd+a", dispatched_actions(gui))

    def test_editor_text_is_not_treated_as_a_committed_cell_value(self) -> None:
        text = observation(observation_id="s00000087", editor_open=True, editor_text="E-1408")
        row = parse_observation_row(text, "3")
        self.assertEqual(row.get("B"), "")
        self.assertFalse(cell_values_match(row.get("B", ""), "E-1408"))


class EnterCellControllerTests(unittest.TestCase):
    def test_execute_prompt_asks_for_the_compound_enter_cell_operation(self) -> None:
        controller, _, _ = make_controller(
            [
                FakeTurn(visible_text="I will start.", stop_reason="stop"),
                FakeTurn(visible_text="Still starting.", stop_reason="stop"),
            ]
        )
        controller.start()
        prompt = controller.openclaw.prompts[0]
        self.assertIn("desktop__enter_cell", prompt)
        self.assertIn("planned-B", prompt)
        self.assertIn("table_col=B", prompt.replace(" ", ""))
        self.assertNotIn("double_click", prompt)
        self.assertNotIn("do: type", prompt)
        self.assertNotIn("key: return", prompt)

    def test_verified_enter_cell_is_checkpointed_and_the_next_cell_is_dispatched(self) -> None:
        register = FakeRegister()

        class FillingOpenClaw(FakeOpenClaw):
            def run_turn(self, prompt: str) -> FakeTurn:
                turn = super().run_turn(prompt)
                if "planned-B" in prompt:
                    register.row["B"] = "planned-B"
                return turn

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
                        "outcome": "verified_success",
                        "mutating": True,
                    }
                ],
            ),
            FakeTurn(visible_text="stop after next prompt", stop_reason="stop"),
            FakeTurn(visible_text="second no-tool", stop_reason="stop"),
        ]
        controller, _, store = make_controller(turns, register=register)
        controller.openclaw = FillingOpenClaw(turns)
        record = controller.start()
        loaded = store.load(controller.task_id)
        self.assertEqual(loaded.checkpoints.get("B", {}).get("value"), "planned-B")
        self.assertGreaterEqual(len(controller.openclaw.prompts), 2)
        self.assertIn("table_col=C", controller.openclaw.prompts[1].replace(" ", ""))
        self.assertIn("desktop__enter_cell", controller.openclaw.prompts[1])
        self.assertNotEqual(record.state, TaskState.COMPLETED)

    def test_uncommitted_editor_text_is_not_checkpointed(self) -> None:
        register = FakeRegister()
        turns = [
            FakeTurn(
                visible_text='B3 editor contains "planned-B".',
                stop_reason="toolUse",
                tool_calls=[
                    {
                        "name": "desktop__enter_cell",
                        "arguments": {
                            "table_row": "3",
                            "table_col": "B",
                            "value": "planned-B",
                        },
                        "outcome": "not_started",
                        "mutating": True,
                    }
                ],
            ),
            FakeTurn(visible_text="Recovering.", stop_reason="stop"),
            FakeTurn(visible_text="Still recovering.", stop_reason="stop"),
        ]
        controller, _, store = make_controller(turns, register=register)
        record = controller.start()
        loaded = store.load(controller.task_id)
        self.assertNotIn("B", loaded.checkpoints)
        self.assertFalse(loaded.unresolved_mutations)
        self.assertEqual(register.row["B"], "")
        self.assertNotEqual(record.block_reason, "An earlier desktop mutation is unresolved. Observe before any retry.")


class EnterCellSurfaceTests(unittest.TestCase):
    def test_dispatch_gate_exposes_enter_cell_and_runs_it(self) -> None:
        from localpilot.dispatch_gate import CellDispatchGate

        gui = FakeGui(editor_open=True, editor_text="E-1408", editor_owned=False)
        gate = CellDispatchGate(gui, dict(TARGET))
        reply = gate.handle(
            "enter_cell",
            {"table_row": "3", "table_col": "B", "value": "E-1408"},
        )
        self.assertIn("outcome: not_started", reply)
        self.assertEqual(gui.committed, "")
        self.assertTrue(gui.editor_open)
        self.assertEqual(dispatched_actions(gui), [])

    def test_gate_remembers_lease_local_editor_ownership_across_enter_cell_calls(self) -> None:
        from localpilot.dispatch_gate import CellDispatchGate

        gui = FakeGui()
        gate = CellDispatchGate(gui, dict(TARGET))
        gui.fail_next["type"] = "outcome: not_started\nThe type was refused before dispatch.\n"
        gui.skip_effect.add("type")
        first = gate.handle(
            "enter_cell",
            {"table_row": "3", "table_col": "B", "value": "E-1408"},
        )
        self.assertIn("outcome: not_started", first)
        self.assertTrue(gui.editor_open)
        self.assertTrue(gui.editor_owned)
        self.assertEqual(gui.editor_text, "")
        gui.skip_effect.discard("type")
        second = gate.handle(
            "enter_cell",
            {"table_row": "3", "table_col": "B", "value": "E-1408"},
        )
        self.assertIn("outcome: verified_success", second)
        self.assertEqual(gui.committed, "E-1408")
        self.assertEqual(dispatched_actions(gui), ["double_click", "type", "type", "key:return"])


if __name__ == "__main__":
    unittest.main()
