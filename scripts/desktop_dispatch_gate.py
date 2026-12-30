#!/usr/bin/env python3
"""MCP gate that enforces per-cell dispatch rules in front of the desktop adapter."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from localpilot.dispatch_gate import CellDispatchGate
from localpilot.enter_cell import enter_cell_tool


class AdapterProcess:
    def __init__(self, argv: list[str]) -> None:
        self.proc = subprocess.Popen(
            argv,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        self._lock = threading.Lock()
        self._next_id = 1
        if self.proc.stdin is None or self.proc.stdout is None:
            raise RuntimeError("Desktop adapter pipes are unavailable.")
        self._rpc("initialize", {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "localpilot-gate", "version": "0.1"}})
        self._notify("notifications/initialized")

    def _notify(self, method: str, params: dict | None = None) -> None:
        assert self.proc.stdin is not None
        message = {"jsonrpc": "2.0", "method": method}
        if params is not None:
            message["params"] = params
        self.proc.stdin.write(json.dumps(message) + "\n")
        self.proc.stdin.flush()

    def _rpc(self, method: str, params: dict | None = None) -> dict:
        assert self.proc.stdin is not None and self.proc.stdout is not None
        with self._lock:
            request_id = self._next_id
            self._next_id += 1
            payload = {"jsonrpc": "2.0", "id": request_id, "method": method, "params": params or {}}
            self.proc.stdin.write(json.dumps(payload) + "\n")
            self.proc.stdin.flush()
            while True:
                line = self.proc.stdout.readline()
                if not line:
                    raise RuntimeError("Desktop adapter closed.")
                reply = json.loads(line)
                if reply.get("id") == request_id:
                    return reply

    def list_tools(self) -> dict:
        reply = self._rpc("tools/list")
        return reply.get("result") or {"tools": []}

    def handle(self, name: str, arguments: dict) -> str:
        reply = self._rpc("tools/call", {"name": name, "arguments": arguments})
        result = reply.get("result") or {}
        content = result.get("content") or []
        text = ""
        if content and isinstance(content[0], dict):
            text = str(content[0].get("text") or "")
        if result.get("isError") and "outcome:" not in text:
            return f"outcome: not_started\n{text}"
        return text

    def close(self) -> None:
        if self.proc.stdin:
            self.proc.stdin.close()
        self.proc.terminate()


def load_target(path: Path) -> dict:
    try:
        payload = json.loads(path.read_text())
    except (OSError, ValueError):
        return {"action": "none"}
    return payload if isinstance(payload, dict) else {"action": "none"}


def serve(adapter: AdapterProcess, target_path: Path) -> None:
    gate = CellDispatchGate(adapter, load_target(target_path))
    current = json.dumps(gate.machine.target, sort_keys=True)
    for line in sys.stdin:
        if not line.strip():
            continue
        try:
            msg = json.loads(line)
        except ValueError:
            continue
        if "id" not in msg:
            continue
        method, params = msg.get("method"), msg.get("params") or {}
        reply = {"jsonrpc": "2.0", "id": msg["id"]}
        if method == "initialize":
            reply["result"] = {
                "protocolVersion": params.get("protocolVersion", "2025-06-18"),
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "desktop", "version": "0.3"},
                "instructions": (
                    "Desktop control for the approved window while a desktop lease is active. "
                    "Enter the authorized cell with desktop__enter_cell, using table_row, "
                    "table_col, and the persisted plan value. Do not sequence low-level "
                    "desktop actions. Do not treat uncommitted editor text as a committed cell value."
                ),
            }
        elif method == "ping":
            reply["result"] = {}
        elif method == "tools/list":
            listed = adapter.list_tools()
            tools = [
                tool
                for tool in (listed.get("tools") or [])
                if isinstance(tool, dict) and tool.get("name") == "observe"
            ]
            tools.append(enter_cell_tool())
            reply["result"] = {"tools": tools}
        elif method == "tools/call":
            target = load_target(target_path)
            encoded = json.dumps(target, sort_keys=True)
            if encoded != current:
                gate = CellDispatchGate(adapter, target)
                current = encoded
            name = str(params.get("name") or "")
            arguments = params.get("arguments") or {}
            text = gate.handle(name, arguments if isinstance(arguments, dict) else {})
            is_error = "outcome: not_started" in text or "outcome: unknown" in text
            reply["result"] = {"content": [{"type": "text", "text": text}], "isError": is_error}
        else:
            reply["error"] = {"code": -32601, "message": "Method not found"}
        sys.stdout.write(json.dumps(reply) + "\n")
        sys.stdout.flush()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--target-path", required=True)
    parser.add_argument("--adapter", required=True)
    parser.add_argument("adapter_args", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    adapter_argv = [sys.executable, "-I", args.adapter] + [
        item for item in args.adapter_args if item != "--"
    ]
    adapter = AdapterProcess(adapter_argv)
    try:
        serve(adapter, Path(args.target_path))
    finally:
        adapter.close()


if __name__ == "__main__":
    main()
