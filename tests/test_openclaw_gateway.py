"""Live OpenClaw Gateway client tests using preserved results and fake runners."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

ASSIGNMENT = Path(__file__).resolve().parent / "fixtures" / "assignment-agent-result.json"
TOOL_HISTORY = Path(__file__).resolve().parent / "fixtures" / "chat-history-tool-turn.json"


class AgentResultParserTests(unittest.TestCase):
    def test_preserved_assignment_result_maps_to_prose_only_turn_fields(self) -> None:
        from localpilot.openclaw_gateway import parse_agent_result

        payload = json.loads(ASSIGNMENT.read_text())
        parsed = parse_agent_result(payload)
        self.assertEqual(parsed.visible_text, "Checking the Calculator first.")
        self.assertEqual(parsed.stop_reason, "stop")
        self.assertEqual(parsed.output_tokens, 6)
        self.assertEqual(parsed.openclaw_status, "ok")
        self.assertEqual(parsed.successful_tool_names, [])
        self.assertEqual(parsed.tool_calls, [])

    def test_history_extraction_pairs_structured_calls_with_adapter_outcomes(self) -> None:
        from localpilot.openclaw_gateway import extract_latest_turn_tool_calls

        history = json.loads(TOOL_HISTORY.read_text())
        calls = extract_latest_turn_tool_calls(history)
        self.assertEqual(len(calls), 2)
        self.assertEqual(calls[0]["name"], "desktop__observe")
        self.assertEqual(calls[0]["arguments"], {"app": "Calculator"})
        self.assertEqual(calls[0]["outcome"], "verified_success")
        self.assertFalse(calls[0]["mutating"])
        self.assertEqual(calls[1]["name"], "desktop__act")
        self.assertEqual(calls[1]["arguments"]["do"], "type")
        self.assertEqual(calls[1]["outcome"], "verified_failure")
        self.assertTrue(calls[1]["mutating"])


class GatewayClientCommandTests(unittest.TestCase):
    def test_run_turn_uses_gateway_json_session_and_does_not_override_the_model(self) -> None:
        from localpilot.openclaw_gateway import OpenClawGatewayClient

        recorded: list[list[str]] = []

        def runner(argv: list[str], timeout: int) -> tuple[int, str, str]:
            recorded.append(list(argv))
            if "chat.history" in argv or (
                len(argv) >= 3 and argv[-3:] == ["gateway", "call", "chat.history"]
            ):
                return 0, json.dumps({"messages": []}), ""
            if "chat.history" in " ".join(argv):
                return 0, json.dumps({"messages": []}), ""
            return 0, ASSIGNMENT.read_text(), ""

        client = OpenClawGatewayClient(
            cli_prefix=["openclaw"],
            session_key="agent:main:dashboard:test-session",
            timeout_seconds=180,
            command_runner=runner,
            history_fetcher=lambda: {"messages": []},
        )
        turn = client.run_turn("Observe Calculator.")
        self.assertEqual(len(recorded), 1)
        argv = recorded[0]
        self.assertEqual(argv[:2], ["openclaw", "agent"])
        self.assertIn("--json", argv)
        self.assertIn("--session-key", argv)
        self.assertEqual(argv[argv.index("--session-key") + 1], "agent:main:dashboard:test-session")
        self.assertIn("--thinking", argv)
        self.assertEqual(argv[argv.index("--thinking") + 1], "off")
        self.assertNotIn("--local", argv)
        self.assertNotIn("--model", argv)
        self.assertNotIn("exec", argv)
        self.assertEqual(turn.visible_text, "Checking the Calculator first.")
        self.assertEqual(turn.stop_reason, "stop")
        self.assertEqual(turn.output_tokens, 6)
        self.assertEqual(turn.tool_calls, [])

    def test_run_turn_attaches_history_tool_calls_when_the_agent_result_omits_them(self) -> None:
        from localpilot.openclaw_gateway import OpenClawGatewayClient

        history = json.loads(TOOL_HISTORY.read_text())
        agent_result = {
            "status": "ok",
            "result": {
                "payloads": [{"text": "Done."}],
                "meta": {
                    "stopReason": "stop",
                    "agentMeta": {
                        "usage": {"output": 40},
                        "terminalReceipt": {"successfulToolNames": ["desktop__observe"]},
                    },
                },
            },
        }

        def runner(argv: list[str], timeout: int) -> tuple[int, str, str]:
            return 0, json.dumps(agent_result), ""

        client = OpenClawGatewayClient(
            cli_prefix=["openclaw"],
            session_key="agent:main:dashboard:tool-session",
            timeout_seconds=60,
            command_runner=runner,
            history_fetcher=lambda: history,
        )
        turn = client.run_turn("Multiply 18 by 7.")
        self.assertEqual(len(turn.tool_calls), 2)
        self.assertEqual(turn.tool_calls[1]["outcome"], "verified_failure")
        self.assertEqual(turn.stop_reason, "stop")

    def test_missing_session_key_is_rejected(self) -> None:
        from localpilot.openclaw_gateway import OpenClawGatewayClient

        with self.assertRaises(ValueError):
            OpenClawGatewayClient(
                cli_prefix=["openclaw"],
                session_key=" ",
                timeout_seconds=30,
                command_runner=lambda argv, timeout: (0, "{}", ""),
                history_fetcher=lambda: {"messages": []},
            )

    def test_create_session_uses_gateway_sessions_create(self) -> None:
        from localpilot.openclaw_gateway import OpenClawGatewayClient

        recorded: list[list[str]] = []

        def runner(argv: list[str], timeout: int) -> tuple[int, str, str]:
            recorded.append(list(argv))
            return 0, json.dumps(
                {
                    "ok": True,
                    "key": "agent:main:dashboard:created",
                    "sessionId": "session-created",
                }
            ), ""

        client = OpenClawGatewayClient(
            cli_prefix=["openclaw"],
            session_key="pending",
            timeout_seconds=30,
            command_runner=runner,
            history_fetcher=lambda: {"messages": []},
        )
        created = client.create_session(agent_id="main")
        self.assertEqual(created["key"], "agent:main:dashboard:created")
        self.assertEqual(client.session_key, "agent:main:dashboard:created")
        joined = " ".join(recorded[0])
        self.assertIn("gateway", joined)
        self.assertIn("sessions.create", joined)
        self.assertNotIn("--local", recorded[0])


class GatewayClientFailureTests(unittest.TestCase):
    def test_nonzero_cli_exit_without_json_becomes_error_status(self) -> None:
        from localpilot.openclaw_gateway import OpenClawGatewayClient

        def runner(argv: list[str], timeout: int) -> tuple[int, str, str]:
            return 1, "", "gateway unavailable"

        client = OpenClawGatewayClient(
            cli_prefix=["openclaw"],
            session_key="agent:main:dashboard:error-session",
            timeout_seconds=30,
            command_runner=runner,
            history_fetcher=lambda: {"messages": []},
        )
        turn = client.run_turn("Observe Calculator.")
        self.assertEqual(turn.openclaw_status, "error")
        self.assertEqual(turn.tool_calls, [])
        self.assertIn("gateway unavailable", turn.visible_text)

    def test_successful_tool_names_without_history_are_recorded_as_unknown_outcomes(self) -> None:
        from localpilot.openclaw_gateway import OpenClawGatewayClient

        payload = {
            "status": "ok",
            "result": {
                "payloads": [{"text": "Acted."}],
                "meta": {
                    "stopReason": "stop",
                    "agentMeta": {
                        "usage": {"output": 12},
                        "terminalReceipt": {"successfulToolNames": ["desktop__act"]},
                    },
                },
            },
        }

        client = OpenClawGatewayClient(
            cli_prefix=["openclaw"],
            session_key="agent:main:dashboard:unknown-session",
            timeout_seconds=30,
            command_runner=lambda argv, timeout: (0, json.dumps(payload), ""),
            history_fetcher=lambda: {"messages": []},
        )
        turn = client.run_turn("Write the note.")
        self.assertEqual(len(turn.tool_calls), 1)
        self.assertEqual(turn.tool_calls[0]["name"], "desktop__act")
        self.assertEqual(turn.tool_calls[0]["outcome"], "unknown")
        self.assertTrue(turn.tool_calls[0]["mutating"])


if __name__ == "__main__":
    unittest.main()
