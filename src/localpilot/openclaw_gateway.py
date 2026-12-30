"""Minimal Gateway-backed OpenClaw client for the Phase 1 controller."""

from __future__ import annotations

import json
import re
import subprocess
import tempfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable

CommandRunner = Callable[[list[str], int], tuple[int, str, str]]
HistoryFetcher = Callable[[], dict[str, Any]]

OUTCOME_RE = re.compile(r"(?:^|\n)outcome:\s*(\S+)")
MUTATING_TOOLS = {"desktop__act", "desktop__enter_cell"}


@dataclass
class GatewayTurn:
    visible_text: str
    stop_reason: str = "stop"
    tool_calls: list[dict[str, Any]] = field(default_factory=list)
    output_tokens: int = 0
    openclaw_status: str = "ok"
    successful_tool_names: list[str] = field(default_factory=list)


@dataclass
class ParsedAgentResult:
    visible_text: str
    stop_reason: str
    output_tokens: int
    openclaw_status: str
    successful_tool_names: list[str]
    tool_calls: list[dict[str, Any]] = field(default_factory=list)


def parse_agent_result(payload: dict[str, Any]) -> ParsedAgentResult:
    result = payload.get("result") if isinstance(payload.get("result"), dict) else payload
    meta = result.get("meta") if isinstance(result, dict) else {}
    if not isinstance(meta, dict):
        meta = {}
    agent_meta = meta.get("agentMeta") if isinstance(meta.get("agentMeta"), dict) else {}
    usage = agent_meta.get("usage") if isinstance(agent_meta.get("usage"), dict) else {}
    receipt = (
        agent_meta.get("terminalReceipt")
        if isinstance(agent_meta.get("terminalReceipt"), dict)
        else {}
    )
    payloads = result.get("payloads") if isinstance(result, dict) else None
    visible = ""
    if isinstance(payloads, list) and payloads:
        first = payloads[0] if isinstance(payloads[0], dict) else {}
        visible = str(first.get("text") or "")
    if not visible:
        visible = str(meta.get("finalAssistantVisibleText") or "")
    stop_reason = str(meta.get("stopReason") or "")
    completion = meta.get("completion") if isinstance(meta.get("completion"), dict) else {}
    if not stop_reason:
        stop_reason = str(completion.get("stopReason") or "")
    names = receipt.get("successfulToolNames") or []
    return ParsedAgentResult(
        visible_text=visible,
        stop_reason=stop_reason or "stop",
        output_tokens=int(usage.get("output") or 0),
        openclaw_status=str(payload.get("status") or "ok"),
        successful_tool_names=[str(name) for name in names],
        tool_calls=[],
    )


def _message_text(content: Any) -> str:
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts: list[str] = []
        for item in content:
            if isinstance(item, dict) and item.get("type") == "text":
                parts.append(str(item.get("text") or ""))
            elif isinstance(item, str):
                parts.append(item)
        return "\n".join(parts)
    return ""


def _parse_outcome(text: str, is_error: bool) -> str:
    match = OUTCOME_RE.search(text or "")
    if match:
        return match.group(1)
    return "unknown" if is_error else "verified_success"


def extract_latest_turn_tool_calls(history: dict[str, Any]) -> list[dict[str, Any]]:
    messages = history.get("messages") if isinstance(history, dict) else None
    if not isinstance(messages, list):
        return []
    last_user = -1
    for index, message in enumerate(messages):
        if isinstance(message, dict) and message.get("role") == "user":
            last_user = index
    window = messages[last_user + 1 :] if last_user >= 0 else messages
    pending: dict[str, dict[str, Any]] = {}
    ordered: list[dict[str, Any]] = []
    for message in window:
        if not isinstance(message, dict):
            continue
        if message.get("role") == "assistant":
            content = message.get("content")
            if not isinstance(content, list):
                continue
            for part in content:
                if not isinstance(part, dict) or part.get("type") != "toolCall":
                    continue
                call = {
                    "id": str(part.get("id") or ""),
                    "name": str(part.get("name") or ""),
                    "arguments": dict(part.get("arguments") or {}),
                    "outcome": "unknown",
                    "mutating": str(part.get("name") or "") in MUTATING_TOOLS,
                }
                ordered.append(call)
                if call["id"]:
                    pending[call["id"]] = call
        elif message.get("role") == "toolResult":
            call_id = str(message.get("toolCallId") or "")
            call = pending.get(call_id)
            if call is None:
                name = str(message.get("toolName") or "")
                call = {
                    "id": call_id,
                    "name": name,
                    "arguments": {},
                    "outcome": "unknown",
                    "mutating": name in MUTATING_TOOLS,
                }
                ordered.append(call)
            text = _message_text(message.get("content"))
            call["outcome"] = _parse_outcome(text, bool(message.get("isError")))
            if not call.get("name"):
                call["name"] = str(message.get("toolName") or "")
                call["mutating"] = call["name"] in MUTATING_TOOLS
    return ordered


def fallback_tool_calls(names: list[str]) -> list[dict[str, Any]]:
    calls: list[dict[str, Any]] = []
    for name in names:
        calls.append(
            {
                "name": name,
                "arguments": {},
                "outcome": "unknown",
                "mutating": name in MUTATING_TOOLS,
            }
        )
    return calls


def default_command_runner(argv: list[str], timeout: int) -> tuple[int, str, str]:
    completed = subprocess.run(
        argv,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        timeout=timeout,
        check=False,
    )
    return completed.returncode, completed.stdout, completed.stderr


class OpenClawGatewayClient:
    def __init__(
        self,
        *,
        cli_prefix: list[str],
        session_key: str,
        timeout_seconds: int,
        command_runner: CommandRunner | None = None,
        history_fetcher: HistoryFetcher | None = None,
        thinking: str = "off",
    ) -> None:
        if not str(session_key).strip():
            raise ValueError("A session key is required for Gateway-backed OpenClaw turns.")
        if not cli_prefix:
            raise ValueError("An OpenClaw CLI prefix is required.")
        self.cli_prefix = list(cli_prefix)
        self.session_key = session_key.strip()
        self.timeout_seconds = int(timeout_seconds)
        self.command_runner = command_runner or default_command_runner
        self.history_fetcher = history_fetcher
        self.thinking = thinking

    def create_session(self, *, agent_id: str = "main") -> dict[str, Any]:
        argv = self.cli_prefix + [
            "gateway",
            "call",
            "sessions.create",
            "--json",
            "--params",
            json.dumps({"agentId": agent_id}),
        ]
        code, stdout, stderr = self.command_runner(argv, self.timeout_seconds)
        payload = _load_json(stdout)
        if code != 0 or not payload.get("ok") or not payload.get("key"):
            raise RuntimeError(stderr.strip() or stdout.strip() or "sessions.create failed")
        self.session_key = str(payload["key"])
        return payload

    def fetch_history(self) -> dict[str, Any]:
        if self.history_fetcher is not None:
            return self.history_fetcher()
        argv = self.cli_prefix + [
            "gateway",
            "call",
            "chat.history",
            "--json",
            "--params",
            json.dumps({"sessionKey": self.session_key, "limit": 200}),
        ]
        code, stdout, stderr = self.command_runner(argv, self.timeout_seconds)
        payload = _load_json(stdout)
        if code != 0:
            raise RuntimeError(stderr.strip() or stdout.strip() or "chat.history failed")
        return payload

    def run_turn(self, prompt: str) -> GatewayTurn:
        with tempfile.NamedTemporaryFile(
            "w", suffix=".txt", delete=False, encoding="utf-8"
        ) as handle:
            handle.write(prompt)
            message_path = handle.name
        argv = self.cli_prefix + [
            "agent",
            "--session-key",
            self.session_key,
            "--message-file",
            message_path,
            "--thinking",
            self.thinking,
            "--timeout",
            str(self.timeout_seconds),
            "--json",
        ]
        try:
            code, stdout, stderr = self.command_runner(argv, self.timeout_seconds + 15)
        finally:
            Path(message_path).unlink(missing_ok=True)
        payload = _load_json(stdout)
        if not payload:
            return GatewayTurn(
                visible_text=stderr.strip() or stdout.strip() or "OpenClaw turn failed.",
                stop_reason="error",
                openclaw_status="error" if code != 0 else "ok",
            )
        parsed = parse_agent_result(payload)
        tool_calls: list[dict[str, Any]] = []
        try:
            history = self.fetch_history()
            tool_calls = extract_latest_turn_tool_calls(history)
        except Exception:
            tool_calls = []
        if not tool_calls and parsed.successful_tool_names:
            tool_calls = fallback_tool_calls(parsed.successful_tool_names)
        status = parsed.openclaw_status
        if code != 0 and status == "ok":
            status = "error"
        return GatewayTurn(
            visible_text=parsed.visible_text,
            stop_reason=parsed.stop_reason,
            tool_calls=tool_calls,
            output_tokens=parsed.output_tokens,
            openclaw_status=status,
            successful_tool_names=parsed.successful_tool_names,
        )


def _load_json(text: str) -> dict[str, Any]:
    stripped = (text or "").strip()
    if not stripped:
        return {}
    try:
        payload = json.loads(stripped)
    except json.JSONDecodeError:
        start = stripped.find("{")
        end = stripped.rfind("}")
        if start < 0 or end <= start:
            return {}
        try:
            payload = json.loads(stripped[start : end + 1])
        except json.JSONDecodeError:
            return {}
    return payload if isinstance(payload, dict) else {}
