"""Phase 1 execution-controller tests with mocked OpenClaw and desktop ports."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from fakes import FakeApproval, FakeClock, FakeDesktop, FakeLease, FakeOpenClaw, FakeTurn
from helpers import COMPLETE_OBSERVATIONS, INCOMPLETE_OBSERVATIONS, calculator_contract
from localpilot.contract import ApprovalRequirements, TaskState
from localpilot.controller import ExecutionController
from localpilot.store import FileTaskStore


FIXTURE = Path(__file__).resolve().parent / "fixtures" / "prose_only_failure.json"


def make_controller(
    turns: list[FakeTurn],
    observations: dict | None = None,
    *,
    lease_active: bool = True,
    approval_granted: bool = False,
    clock: FakeClock | None = None,
    store: FileTaskStore | None = None,
) -> tuple[ExecutionController, FakeOpenClaw, FakeDesktop, FileTaskStore]:
    openclaw = FakeOpenClaw(turns)
    desktop = FakeDesktop(observations or dict(INCOMPLETE_OBSERVATIONS))
    task_store = store or FileTaskStore(Path(tempfile.mkdtemp()))
    controller = ExecutionController(
        openclaw=openclaw,
        desktop=desktop,
        lease=FakeLease(lease_active),
        approval=FakeApproval(approval_granted),
        clock=clock or FakeClock(),
        store=task_store,
    )
    return controller, openclaw, desktop, task_store


class TaskStateMachineTests(unittest.TestCase):
    def test_required_states_exist(self) -> None:
        expected = {
            "pending",
            "running",
            "awaiting_approval",
            "verifying",
            "completed",
            "blocked",
            "failed",
            "cancelled",
        }
        self.assertEqual({state.value for state in TaskState}, expected)

    def test_create_persists_pending_task(self) -> None:
        controller, _, _, store = make_controller([])
        record = controller.create(calculator_contract())
        self.assertEqual(record.state, TaskState.PENDING)
        loaded = store.load("task-calc-1")
        self.assertEqual(loaded.state, TaskState.PENDING)
        self.assertEqual(loaded.contract.objective, record.contract.objective)


class TurnVersusTaskCompletionTests(unittest.TestCase):
    def test_openclaw_completed_turn_is_not_task_completion(self) -> None:
        fixture = json.loads(FIXTURE.read_text())
        controller, openclaw, _, _ = make_controller(
            [
                FakeTurn(
                    visible_text=fixture["visible_text"],
                    stop_reason=fixture["stop_reason"],
                    tool_calls=fixture["tool_calls"],
                    output_tokens=fixture["output_tokens"],
                    openclaw_status=fixture["openclaw_status"],
                ),
                FakeTurn(visible_text="Still checking.", stop_reason="stop"),
            ]
        )
        controller.create(calculator_contract())
        record = controller.start("task-calc-1")
        self.assertNotEqual(record.state, TaskState.COMPLETED)
        self.assertEqual(record.last_openclaw_status, "ok")
        self.assertEqual(record.last_stop_reason, "stop")
        self.assertEqual(len(openclaw.prompts), 2)


class ProseOnlyStopTests(unittest.TestCase):
    def test_preserved_six_token_prose_only_failure_gets_one_continuation_then_blocks(
        self,
    ) -> None:
        fixture = json.loads(FIXTURE.read_text())
        self.assertEqual(fixture["visible_text"], "Checking the Calculator first.")
        self.assertEqual(fixture["output_tokens"], 6)
        self.assertEqual(fixture["tool_calls"], [])
        controller, openclaw, _, store = make_controller(
            [
                FakeTurn(
                    visible_text=fixture["visible_text"],
                    stop_reason=fixture["stop_reason"],
                    output_tokens=fixture["output_tokens"],
                    tool_calls=[],
                    openclaw_status=fixture["openclaw_status"],
                ),
                FakeTurn(
                    visible_text="Checking the Calculator first.",
                    stop_reason="stop",
                    output_tokens=6,
                    tool_calls=[],
                ),
            ]
        )
        controller.create(calculator_contract())
        record = controller.start("task-calc-1")
        self.assertEqual(record.state, TaskState.BLOCKED)
        self.assertEqual(record.prose_only_continuations, 1)
        self.assertEqual(len(record.turns), 2)
        self.assertEqual(record.turns[0].visible_text, "Checking the Calculator first.")
        self.assertEqual(record.turns[0].output_tokens, 6)
        self.assertEqual(record.turns[0].tool_calls, [])
        self.assertIn("structured", openclaw.prompts[1].lower())
        self.assertIn("desktop", openclaw.prompts[1].lower())
        self.assertEqual(store.load("task-calc-1").state, TaskState.BLOCKED)
        self.assertNotEqual(record.state, TaskState.COMPLETED)

    def test_one_continuation_can_elicit_a_structured_action(self) -> None:
        controller, openclaw, desktop, _ = make_controller(
            [
                FakeTurn(
                    visible_text="Checking the Calculator first.",
                    stop_reason="stop",
                    output_tokens=6,
                ),
                FakeTurn(
                    visible_text="",
                    stop_reason="toolUse",
                    tool_calls=[
                        {
                            "name": "desktop__observe",
                            "arguments": {"app": "Calculator"},
                            "outcome": "verified_success",
                            "mutating": False,
                        }
                    ],
                ),
                FakeTurn(
                    visible_text="The display is still 0.",
                    stop_reason="stop",
                ),
            ],
            observations=dict(INCOMPLETE_OBSERVATIONS),
        )
        controller.create(calculator_contract(action_budget=4))
        record = controller.start("task-calc-1")
        self.assertEqual(record.prose_only_continuations, 1)
        self.assertEqual(record.tool_calls[0]["name"], "desktop__observe")
        self.assertGreaterEqual(len(openclaw.prompts), 2)
        self.assertNotEqual(record.state, TaskState.COMPLETED)
        self.assertIn(record.state, {TaskState.BLOCKED, TaskState.FAILED, TaskState.RUNNING})
        self.assertTrue(desktop.observe_calls)


class IndependentVerificationTests(unittest.TestCase):
    def test_model_completion_claim_without_evidence_does_not_complete(self) -> None:
        controller, _, desktop, _ = make_controller(
            [
                FakeTurn(
                    visible_text="Done. The note contains Total: 60.",
                    stop_reason="stop",
                    tool_calls=[
                        {
                            "name": "desktop__observe",
                            "arguments": {"app": "Calculator"},
                            "outcome": "verified_success",
                            "mutating": False,
                        }
                    ],
                )
            ]
        )
        controller.create(calculator_contract())
        record = controller.start("task-calc-1")
        self.assertEqual(record.state, TaskState.BLOCKED)
        self.assertFalse(record.verification.passed)
        self.assertTrue(desktop.observe_calls)
        self.assertNotEqual(record.state, TaskState.COMPLETED)

    def test_independent_verification_can_complete_the_task(self) -> None:
        observations = dict(INCOMPLETE_OBSERVATIONS)
        desktop = FakeDesktop(observations)

        class CompletingOpenClaw(FakeOpenClaw):
            def run_turn(self, prompt: str) -> FakeTurn:
                turn = super().run_turn(prompt)
                desktop.observations = dict(COMPLETE_OBSERVATIONS)
                return turn

        store = FileTaskStore(Path(tempfile.mkdtemp()))
        controller = ExecutionController(
            openclaw=CompletingOpenClaw(
                [
                    FakeTurn(
                        visible_text="Wrote Total: 60.",
                        stop_reason="stop",
                        tool_calls=[
                            {
                                "name": "desktop__act",
                                "arguments": {"do": "set_value"},
                                "outcome": "verified_success",
                                "mutating": True,
                            }
                        ],
                    )
                ]
            ),
            desktop=desktop,
            lease=FakeLease(True),
            approval=FakeApproval(False),
            clock=FakeClock(),
            store=store,
        )
        controller.create(calculator_contract())
        record = controller.start("task-calc-1")
        self.assertEqual(record.state, TaskState.COMPLETED)
        self.assertTrue(record.verification.passed)
        self.assertEqual(store.load("task-calc-1").state, TaskState.COMPLETED)


class MutationTrackingTests(unittest.TestCase):
    def test_uncertain_mutation_is_recorded_and_not_blindly_retried(self) -> None:
        controller, openclaw, _, _ = make_controller(
            [
                FakeTurn(
                    visible_text="",
                    stop_reason="toolUse",
                    tool_calls=[
                        {
                            "name": "desktop__act",
                            "arguments": {"do": "set_value", "text": "Total: 60"},
                            "outcome": "unknown",
                            "mutating": True,
                        }
                    ],
                ),
                FakeTurn(
                    visible_text="",
                    stop_reason="toolUse",
                    tool_calls=[
                        {
                            "name": "desktop__act",
                            "arguments": {"do": "set_value", "text": "Total: 60"},
                            "outcome": "verified_success",
                            "mutating": True,
                        }
                    ],
                ),
            ]
        )
        controller.create(calculator_contract())
        record = controller.start("task-calc-1")
        self.assertEqual(len(record.unresolved_mutations), 1)
        self.assertEqual(record.unresolved_mutations[0]["outcome"], "unknown")
        self.assertEqual(record.state, TaskState.BLOCKED)
        self.assertEqual(len(openclaw.prompts), 1)
        self.assertIn("observe", record.block_reason.lower())


class PolicyAndBudgetTests(unittest.TestCase):
    def test_missing_lease_blocks_before_openclaw(self) -> None:
        controller, openclaw, _, _ = make_controller([], lease_active=False)
        controller.create(calculator_contract())
        record = controller.start("task-calc-1")
        self.assertEqual(record.state, TaskState.BLOCKED)
        self.assertEqual(openclaw.prompts, [])
        self.assertIn("lease", record.block_reason.lower())

    def test_required_approval_waits_without_calling_openclaw(self) -> None:
        controller, openclaw, _, _ = make_controller([])
        controller.create(
            calculator_contract(
                approval=ApprovalRequirements(
                    required=True,
                    reason="Desktop mutation requires operator approval.",
                )
            )
        )
        record = controller.start("task-calc-1")
        self.assertEqual(record.state, TaskState.AWAITING_APPROVAL)
        self.assertEqual(openclaw.prompts, [])

    def test_granted_approval_allows_start(self) -> None:
        controller, openclaw, _, _ = make_controller(
            [
                FakeTurn(visible_text="Checking the Calculator first.", output_tokens=6),
                FakeTurn(visible_text="Checking the Calculator first.", output_tokens=6),
            ],
            approval_granted=True,
        )
        controller.create(
            calculator_contract(
                approval=ApprovalRequirements(required=True, reason="Need approval.")
            )
        )
        record = controller.start("task-calc-1")
        self.assertEqual(len(openclaw.prompts), 2)
        self.assertEqual(record.state, TaskState.BLOCKED)

    def test_forbidden_tool_fails_the_task(self) -> None:
        controller, _, _, _ = make_controller(
            [
                FakeTurn(
                    visible_text="",
                    stop_reason="toolUse",
                    tool_calls=[
                        {
                            "name": "read",
                            "arguments": {"path": "calc-note.txt"},
                            "outcome": "verified_success",
                            "mutating": False,
                        }
                    ],
                )
            ]
        )
        controller.create(calculator_contract())
        record = controller.start("task-calc-1")
        self.assertEqual(record.state, TaskState.FAILED)
        self.assertIn("read", record.fail_reason)

    def test_action_budget_blocks_further_tool_calls(self) -> None:
        controller, _, _, _ = make_controller(
            [
                FakeTurn(
                    visible_text="",
                    stop_reason="toolUse",
                    tool_calls=[
                        {
                            "name": "desktop__observe",
                            "arguments": {"app": "Calculator"},
                            "outcome": "verified_success",
                            "mutating": False,
                        },
                        {
                            "name": "desktop__observe",
                            "arguments": {"app": "TextEdit"},
                            "outcome": "verified_success",
                            "mutating": False,
                        },
                    ],
                )
            ]
        )
        controller.create(calculator_contract(action_budget=1))
        record = controller.start("task-calc-1")
        self.assertEqual(record.state, TaskState.BLOCKED)
        self.assertIn("budget", record.block_reason.lower())

    def test_timeout_fails_the_task(self) -> None:
        clock = FakeClock(now=1_000.0)

        class SlowOpenClaw(FakeOpenClaw):
            def run_turn(self, prompt: str) -> FakeTurn:
                clock.now += 200
                return super().run_turn(prompt)

        store = FileTaskStore(Path(tempfile.mkdtemp()))
        controller = ExecutionController(
            openclaw=SlowOpenClaw(
                [FakeTurn(visible_text="Checking the Calculator first.", output_tokens=6)]
            ),
            desktop=FakeDesktop(dict(INCOMPLETE_OBSERVATIONS)),
            lease=FakeLease(True),
            approval=FakeApproval(False),
            clock=clock,
            store=store,
        )
        controller.create(calculator_contract(timeout_seconds=30))
        record = controller.start("task-calc-1")
        self.assertEqual(record.state, TaskState.FAILED)
        self.assertIn("timeout", record.fail_reason.lower())

    def test_cancel_marks_cancelled(self) -> None:
        controller, _, _, store = make_controller([])
        controller.create(calculator_contract())
        record = controller.cancel("task-calc-1")
        self.assertEqual(record.state, TaskState.CANCELLED)
        self.assertEqual(store.load("task-calc-1").state, TaskState.CANCELLED)


class ProcedureGuidanceTests(unittest.TestCase):
    def test_procedure_guidance_is_supplied_without_executing_or_persisting_a_skill(
        self,
    ) -> None:
        controller, openclaw, _, _ = make_controller(
            [
                FakeTurn(visible_text="Checking the Calculator first.", output_tokens=6),
                FakeTurn(visible_text="Checking the Calculator first.", output_tokens=6),
            ]
        )
        contract = calculator_contract()
        controller.create(contract)
        controller.start("task-calc-1")
        self.assertIn(contract.procedure.guidance, openclaw.prompts[0])
        self.assertIn("desktop__observe", openclaw.prompts[0])
        self.assertNotIn("click row", contract.procedure.guidance.lower())
        self.assertFalse(hasattr(contract.procedure, "save"))


if __name__ == "__main__":
    unittest.main()
