"""Dispatch-time cell execution, outcome classification, and continuation regressions."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from fakes import FakeApproval, FakeClock, FakeLease, FakeOpenClaw, FakeTurn
from test_incremental_execution import FakeExport, FakeRegister, FakeSource, evaluation_for, make_controller
from test_plan import sample_plan
from localpilot.contract import TaskState
from localpilot.store import FileTaskStore


TARGET = {
    "table_row": "3",
    "table_col": "B",
    "header": "employee ID",
    "value": "E-1408",
    "action": "enter",
}

OBS_TARGET = """
operation_id: op-1
outcome: verified_success
observation: s00000070
  element_id=37 AXCell "Felix Ortega" table_row=3 table_col=A
  element_id=38 AXCell (no text) table_row=3 table_col=B
"""

OBS_EDITOR_EMPTY = """
operation_id: op-3
outcome: verified_success
observation: s00000072
Inline editor open in cell table_row=3 table_col=B.
  element_id=37 AXCell "Felix Ortega" table_row=3 table_col=A
  element_id=38 AXCell "Is Editing" table_row=3 table_col=B selected
   element_id=39 AXTextArea (no text) table_row=3 table_col=B selected
"""

OBS_EDITOR_TYPED = """
operation_id: op-5
outcome: verified_success
observation: s00000073
Inline editor open in cell table_row=3 table_col=B.
  element_id=37 AXCell "Felix Ortega" table_row=3 table_col=A
  element_id=38 AXCell "Is Editing" table_row=3 table_col=B selected
   element_id=39 AXTextArea "E-1408" table_row=3 table_col=B selected
"""

OBS_COMMITTED = """
operation_id: op-7
outcome: verified_success
observation: s00000074
  element_id=37 AXCell "Felix Ortega" table_row=3 table_col=A
  element_id=38 AXCell "E-1408" table_row=3 table_col=B
"""

OBS_EMPTY_AFTER = """
operation_id: op-6
outcome: verified_success
observation: s00000074
  element_id=37 AXCell "Felix Ortega" table_row=3 table_col=A
  element_id=38 AXCell (no text) table_row=3 table_col=B
"""


class FakeDownstream:
    def __init__(self) -> None:
        self.calls: list[tuple[str, dict]] = []
        self.replies: list[str] = []

    def handle(self, name: str, arguments: dict) -> str:
        self.calls.append((name, dict(arguments)))
        if self.replies:
            return self.replies.pop(0)
        if name == "observe":
            return OBS_TARGET
        return "operation_id: op-x\noutcome: verified_success\n"


def make_gate(downstream=None, target=None):
    from localpilot.dispatch_gate import CellDispatchGate

    return CellDispatchGate(downstream or FakeDownstream(), target or dict(TARGET))


class OutcomeClassificationTests(unittest.TestCase):
    def test_not_started_is_a_pre_dispatch_rejection(self) -> None:
        from localpilot.outcomes import classify_act_outcome

        classified = classify_act_outcome("not_started")
        self.assertEqual(classified, "pre_dispatch_rejection")
        self.assertNotEqual(classified, "unresolved_dispatched")

    def test_dispatched_unverified_requires_independent_readback(self) -> None:
        from localpilot.outcomes import classify_act_outcome, requires_independent_readback

        self.assertEqual(classify_act_outcome("dispatched_unverified"), "dispatched_unverified")
        self.assertTrue(requires_independent_readback("dispatched_unverified"))
        self.assertFalse(requires_independent_readback("not_started"))
        self.assertFalse(requires_independent_readback("verified_success"))

    def test_unknown_dispatched_outcomes_remain_uncertain(self) -> None:
        from localpilot.outcomes import classify_act_outcome

        self.assertEqual(classify_act_outcome("unknown"), "uncertain")
        self.assertEqual(classify_act_outcome("timeout"), "uncertain")
        self.assertEqual(classify_act_outcome("verified_failure"), "uncertain")


class DispatchSequenceTests(unittest.TestCase):
    def test_stale_type_is_prevented_before_dispatch(self) -> None:
        downstream = FakeDownstream()
        gate = make_gate(downstream)
        gate.handle("observe", {"rows": "3"})
        gate.handle(
            "act",
            {
                "do": "double_click",
                "observation": "s00000070",
                "table_row": "3",
                "table_col": "B",
            },
        )
        reply = gate.handle(
            "act",
            {
                "do": "type",
                "text": "E-1408",
                "observation": "s00000070",
                "table_row": "3",
                "table_col": "B",
            },
        )
        self.assertIn("outcome: not_started", reply)
        self.assertEqual([name for name, _ in downstream.calls], ["observe", "act"])
        self.assertNotIn("type", [args.get("do") for _, args in downstream.calls])

    def test_return_is_prevented_when_editor_text_does_not_match(self) -> None:
        downstream = FakeDownstream()
        downstream.replies = [
            OBS_TARGET,
            "outcome: verified_success\ndouble_click dispatched: yes\n",
            OBS_EDITOR_EMPTY,
        ]
        gate = make_gate(downstream)
        gate.handle("observe", {"rows": "3"})
        gate.handle(
            "act",
            {
                "do": "double_click",
                "observation": "s00000070",
                "table_row": "3",
                "table_col": "B",
            },
        )
        gate.handle("observe", {"rows": "3"})
        reply = gate.handle(
            "act",
            {
                "do": "key",
                "key": "return",
                "observation": "s00000072",
                "table_row": "3",
                "table_col": "B",
            },
        )
        self.assertIn("outcome: not_started", reply)
        self.assertNotIn("return", [args.get("key") for _, args in downstream.calls])

    def test_six_call_failure_trace_is_stopped_at_dispatch_time(self) -> None:
        downstream = FakeDownstream()
        downstream.replies = [
            OBS_TARGET,
            "outcome: verified_success\ndouble_click dispatched: yes\nOne inline editor is now nested in table_row=3 table_col=B.\n",
            "outcome: not_started\nThat observation is stale. Call observe again.\n",
            OBS_EDITOR_EMPTY,
            "outcome: dispatched_unverified\nkey dispatched: yes\nThe editor in table_row=3 table_col=B closed.\n",
            OBS_EMPTY_AFTER,
        ]
        gate = make_gate(downstream)
        replies = [
            gate.handle("observe", {"app": "Numbers", "rows": "3", "within": "AXTable"}),
            gate.handle(
                "act",
                {
                    "do": "double_click",
                    "observation": "s00000070",
                    "table_row": "3",
                    "table_col": "B",
                },
            ),
            gate.handle(
                "act",
                {
                    "do": "type",
                    "text": "E-1408",
                    "observation": "s00000070",
                    "table_row": "3",
                    "table_col": "B",
                },
            ),
            gate.handle("observe", {"app": "Numbers", "rows": "3", "within": "AXTable"}),
            gate.handle(
                "act",
                {
                    "do": "key",
                    "key": "return",
                    "observation": "s00000072",
                    "table_row": "3",
                    "table_col": "B",
                },
            ),
            gate.handle("observe", {"app": "Numbers", "rows": "3", "within": "AXTable"}),
        ]
        forwarded = [(name, args.get("do"), args.get("key"), args.get("observation")) for name, args in downstream.calls]
        self.assertEqual(forwarded[0][0], "observe")
        self.assertEqual(forwarded[1][1], "double_click")
        self.assertNotIn(("act", "type", None, "s00000070"), forwarded)
        self.assertNotIn("return", [item[2] for item in forwarded])
        self.assertIn("outcome: not_started", replies[2])
        self.assertIn("outcome: not_started", replies[4])
        self.assertFalse(gate.machine.checkpoint_ready)

    def test_pre_dispatch_rejection_allows_bounded_recovery_after_observe(self) -> None:
        downstream = FakeDownstream()
        downstream.replies = [
            OBS_TARGET,
            "outcome: verified_success\ndouble_click dispatched: yes\n",
            OBS_EDITOR_EMPTY,
            "outcome: verified_success\ntype dispatched: yes\n",
        ]
        gate = make_gate(downstream)
        gate.handle("observe", {"rows": "3"})
        gate.handle(
            "act",
            {
                "do": "double_click",
                "observation": "s00000070",
                "table_row": "3",
                "table_col": "B",
            },
        )
        refused = gate.handle(
            "act",
            {
                "do": "type",
                "text": "E-1408",
                "observation": "s00000070",
                "table_row": "3",
                "table_col": "B",
            },
        )
        self.assertIn("outcome: not_started", refused)
        blocked = gate.handle(
            "act",
            {
                "do": "type",
                "text": "E-1408",
                "observation": "s00000070",
                "table_row": "3",
                "table_col": "B",
            },
        )
        self.assertIn("outcome: not_started", blocked)
        gate.handle("observe", {"rows": "3"})
        recovered = gate.handle(
            "act",
            {
                "do": "type",
                "text": "E-1408",
                "observation": "s00000072",
                "table_row": "3",
                "table_col": "B",
            },
        )
        self.assertIn("outcome: verified_success", recovered)
        self.assertEqual(downstream.calls[-1][1]["do"], "type")

    def test_dispatched_unverified_return_requires_independent_committed_readback(self) -> None:
        downstream = FakeDownstream()
        downstream.replies = [
            OBS_TARGET,
            "outcome: verified_success\ndouble_click dispatched: yes\n",
            OBS_EDITOR_EMPTY,
            "outcome: verified_success\ntype dispatched: yes\n",
            OBS_EDITOR_TYPED,
            "outcome: dispatched_unverified\nkey dispatched: yes\n",
            OBS_COMMITTED,
        ]
        gate = make_gate(downstream)
        sequence = [
            ("observe", {"rows": "3"}),
            ("act", {"do": "double_click", "observation": "s00000070", "table_row": "3", "table_col": "B"}),
            ("observe", {"rows": "3"}),
            ("act", {"do": "type", "text": "E-1408", "observation": "s00000072", "table_row": "3", "table_col": "B"}),
            ("observe", {"rows": "3"}),
            ("act", {"do": "key", "key": "return", "observation": "s00000073", "table_row": "3", "table_col": "B"}),
        ]
        for name, args in sequence:
            gate.handle(name, args)
        self.assertFalse(gate.machine.checkpoint_ready)
        premature = gate.handle(
            "act",
            {"do": "double_click", "observation": "s00000073", "table_row": "3", "table_col": "C"},
        )
        self.assertIn("outcome: not_started", premature)
        gate.handle("observe", {"rows": "3"})
        self.assertTrue(gate.machine.checkpoint_ready)
        self.assertEqual(gate.machine.committed_value, "E-1408")

    def test_dispatched_operation_is_not_blindly_replayed(self) -> None:
        downstream = FakeDownstream()
        downstream.replies = [
            OBS_TARGET,
            "outcome: dispatched_unverified\ndouble_click dispatched: yes\n",
        ]
        gate = make_gate(downstream)
        gate.handle("observe", {"rows": "3"})
        first = gate.handle(
            "act",
            {
                "do": "double_click",
                "observation": "s00000070",
                "table_row": "3",
                "table_col": "B",
            },
        )
        self.assertIn("outcome: dispatched_unverified", first)
        replay = gate.handle(
            "act",
            {
                "do": "double_click",
                "observation": "s00000070",
                "table_row": "3",
                "table_col": "B",
            },
        )
        self.assertIn("outcome: not_started", replay)
        self.assertEqual(len([args for name, args in downstream.calls if args.get("do") == "double_click"]), 1)


class ControllerOutcomeTests(unittest.TestCase):
    def test_controller_does_not_treat_not_started_as_unresolved_dispatched_mutation(self) -> None:
        six_call_trace = [
            {
                "name": "desktop__enter_cell",
                "arguments": {
                    "table_row": "3",
                    "table_col": "B",
                    "value": "planned-B",
                },
                "outcome": "not_started",
                "mutating": True,
            },
        ]
        turns = [
            FakeTurn(visible_text="B3 still empty.", stop_reason="stop", tool_calls=six_call_trace),
            FakeTurn(visible_text="Recovering B.", stop_reason="stop"),
            FakeTurn(visible_text="Still recovering.", stop_reason="stop"),
        ]
        controller, register, store = make_controller(turns)
        record = controller.start()
        loaded = store.load(controller.task_id)
        self.assertFalse(loaded.unresolved_mutations)
        self.assertEqual(register.row["B"], "")
        self.assertNotEqual(record.block_reason, "An earlier desktop mutation is unresolved. Observe before any retry.")
        self.assertGreaterEqual(len(controller.openclaw.prompts), 2)

    def test_dispatched_unverified_return_checkpoints_only_after_independent_match(self) -> None:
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
                        "outcome": "dispatched_unverified",
                        "mutating": True,
                    },
                ],
            ),
            FakeTurn(visible_text="next", stop_reason="stop"),
            FakeTurn(visible_text="still next", stop_reason="stop"),
        ]
        controller, _, store = make_controller(turns, register=register)
        controller.openclaw = FillingOpenClaw(turns)
        controller.start()
        loaded = store.load(controller.task_id)
        self.assertEqual(loaded.checkpoints.get("B", {}).get("value"), "planned-B")
        self.assertFalse(loaded.unresolved_mutations)


if __name__ == "__main__":
    unittest.main()
