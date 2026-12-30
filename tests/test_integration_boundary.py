"""Controller-to-Gateway boundary tests using preserved assignment JSON."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from fakes import FakeApproval, FakeClock, FakeDesktop, FakeLease
from helpers import INCOMPLETE_OBSERVATIONS, calculator_contract
from localpilot.contract import TaskState
from localpilot.controller import ExecutionController
from localpilot.store import FileTaskStore

ASSIGNMENT = Path(__file__).resolve().parent / "fixtures" / "assignment-agent-result.json"


class IntegrationBoundaryTests(unittest.TestCase):
    def test_preserved_gateway_assignment_result_is_not_task_completion(self) -> None:
        from localpilot.openclaw_gateway import OpenClawGatewayClient

        prompts: list[str] = []

        def runner(argv: list[str], timeout: int) -> tuple[int, str, str]:
            if "--message-file" in argv:
                message_path = Path(argv[argv.index("--message-file") + 1])
                prompts.append(message_path.read_text())
            return 0, ASSIGNMENT.read_text(), ""

        client = OpenClawGatewayClient(
            cli_prefix=["openclaw"],
            session_key="agent:main:dashboard:boundary",
            timeout_seconds=30,
            command_runner=runner,
            history_fetcher=lambda: {"messages": []},
        )
        store = FileTaskStore(Path(tempfile.mkdtemp()))
        controller = ExecutionController(
            openclaw=client,
            desktop=FakeDesktop(dict(INCOMPLETE_OBSERVATIONS)),
            lease=FakeLease(True),
            approval=FakeApproval(False),
            clock=FakeClock(),
            store=store,
        )
        controller.create(calculator_contract())
        record = controller.start("task-calc-1")
        self.assertEqual(record.state, TaskState.BLOCKED)
        self.assertNotEqual(record.state, TaskState.COMPLETED)
        self.assertEqual(record.prose_only_continuations, 1)
        self.assertEqual(len(record.turns), 2)
        self.assertEqual(record.turns[0].visible_text, "Checking the Calculator first.")
        self.assertEqual(record.turns[0].output_tokens, 6)
        self.assertEqual(record.turns[0].tool_calls, [])
        self.assertEqual(len(prompts), 2)
        self.assertIn("structured", prompts[1].lower())

    def test_uncertain_live_mutation_from_history_is_not_blindly_retried(self) -> None:
        from localpilot.openclaw_gateway import OpenClawGatewayClient

        history = json.loads(
            (Path(__file__).resolve().parent / "fixtures" / "chat-history-tool-turn.json").read_text()
        )
        agent_result = {
            "status": "ok",
            "result": {
                "payloads": [{"text": "I entered 18."}],
                "meta": {
                    "stopReason": "stop",
                    "agentMeta": {
                        "usage": {"output": 20},
                        "terminalReceipt": {
                            "successfulToolNames": ["desktop__observe"]
                        },
                    },
                },
            },
        }
        run_count = {"n": 0}

        def runner(argv: list[str], timeout: int) -> tuple[int, str, str]:
            run_count["n"] += 1
            return 0, json.dumps(agent_result), ""

        client = OpenClawGatewayClient(
            cli_prefix=["openclaw"],
            session_key="agent:main:dashboard:mutation",
            timeout_seconds=30,
            command_runner=runner,
            history_fetcher=lambda: history,
        )
        store = FileTaskStore(Path(tempfile.mkdtemp()))
        controller = ExecutionController(
            openclaw=client,
            desktop=FakeDesktop(dict(INCOMPLETE_OBSERVATIONS)),
            lease=FakeLease(True),
            approval=FakeApproval(False),
            clock=FakeClock(),
            store=store,
        )
        controller.create(calculator_contract())
        record = controller.start("task-calc-1")
        self.assertEqual(record.state, TaskState.BLOCKED)
        self.assertEqual(run_count["n"], 1)
        self.assertEqual(len(record.unresolved_mutations), 1)
        self.assertEqual(record.unresolved_mutations[0]["outcome"], "verified_failure")
        self.assertIn("observe", record.block_reason.lower())
        self.assertNotEqual(record.state, TaskState.COMPLETED)


if __name__ == "__main__":
    unittest.main()
