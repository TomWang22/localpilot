#!/usr/bin/env python3
"""MCP server for the generic evaluation tool surface.

This process does not start a live desktop session by itself. The operator
supplies a JSON config that names authorized roots, approved documents, and
the desktop adapter command.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from collections.abc import Callable
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

from desktop_dispatch_gate import AdapterProcess
from localpilot.evaluation_surface import EvaluationSurface
from localpilot.numbers_live import numbers_export_runner


OpenRunner = Callable[[list[str]], tuple[int, str, str]]


def _run_open(argv: list[str]) -> tuple[int, str, str]:
    completed = subprocess.run(
        argv,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        check=False,
    )
    return completed.returncode, completed.stdout, completed.stderr


class LiveDesktop:
    def __init__(
        self,
        adapter: AdapterProcess,
        app: str,
        *,
        runner: OpenRunner | None = None,
    ) -> None:
        self.adapter = adapter
        self.app = app
        self.runner = runner or _run_open
        self.last_open: dict[str, object] = {}

    def open_document(self, path: Path) -> None:
        command = ["open", "-a", self.app, str(path)]
        returncode, stdout, stderr = self.runner(command)
        self.last_open = {
            "command": command,
            "returncode": returncode,
            "stdout": stdout,
            "stderr": stderr,
        }
        if returncode != 0:
            raise RuntimeError(stderr.strip() or "Document open failed.")
        for _ in range(20):
            if self.list_windows(self.app):
                return
            time.sleep(0.5)

    def list_windows(self, app: str) -> list[dict[str, str]]:
        reply = self.adapter.handle("list_windows", {"app": app})
        if "App is not open." in reply:
            return []
        if (
            "outcome: not_started" in reply
            or "outcome: unknown" in reply
            or "outcome: dispatched_unverified" in reply
        ):
            detail = reply.strip()
            if detail.startswith("outcome:"):
                detail = detail.split("\n", 1)[-1].strip()
            raise RuntimeError(
                ("Window enumeration failed.\n" + detail)
                if detail
                else "Window enumeration failed."
            )
        payload = reply
        if payload.startswith("outcome:"):
            payload = payload.split("\n", 1)[-1]
        try:
            parsed = json.loads(payload)
        except ValueError as exc:
            raise RuntimeError("Window enumeration returned an unreadable reply.") from exc
        if not isinstance(parsed, list):
            raise RuntimeError("Window enumeration returned an unreadable reply.")
        windows: list[dict[str, str]] = []
        for item in parsed:
            if not isinstance(item, dict):
                continue
            windows.append(
                {
                    "app": str(item.get("app") or app),
                    "pid": str(item.get("pid") or ""),
                    "window_id": str(item.get("window_id") or ""),
                    "title": str(item.get("title") or item.get("window") or ""),
                }
            )
        return windows

    def handle(self, name: str, arguments: dict) -> str:
        mapped = "observe" if name == "observe" else name
        return self.adapter.handle(mapped, arguments)


TOOLS = [
    {
        "name": "files_list",
        "description": "List an authorized directory. Use . for the authorized root.",
        "inputSchema": {
            "type": "object",
            "properties": {"path": {"type": "string"}},
            "required": ["path"],
        },
    },
    {
        "name": "files_read",
        "description": "Read an authorized text file.",
        "inputSchema": {
            "type": "object",
            "properties": {"path": {"type": "string"}},
            "required": ["path"],
        },
    },
    {
        "name": "document_open",
        "description": "Open an approved existing document from a closed state and bind the resulting window.",
        "inputSchema": {
            "type": "object",
            "properties": {"path": {"type": "string"}},
            "required": ["path"],
        },
    },
    {
        "name": "document_observe",
        "description": "Observe the bound spreadsheet table. Optional rows selects a table row or range.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "rows": {"type": "string"},
            },
        },
    },
    {
        "name": "document_authorize_target",
        "description": "Authorize one observed data cell for compound GUI entry.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "table_row": {"type": "string"},
                "table_col": {"type": "string"},
                "value": {"type": "string"},
            },
            "required": ["table_row", "table_col", "value"],
        },
    },
    {
        "name": "enter_cell",
        "description": "Enter one cell in the bound spreadsheet. Observation, authorization, and independent commit verification happen internally.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "table_row": {"type": "string"},
                "table_col": {"type": "string"},
                "value": {"type": "string"},
            },
            "required": ["table_row", "table_col", "value"],
        },
    },
    {
        "name": "document_export",
        "description": "Export the bound document to the configured working path.",
        "inputSchema": {"type": "object", "properties": {}},
    },
    {
        "name": "document_verify",
        "description": "Independently verify one saved workbook row.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "row": {"type": "integer"},
                "expected": {"type": "object"},
            },
            "required": ["row", "expected"],
        },
    },
]


READ_ONLY_TOOLS = {
    "files_list",
    "files_read",
    "document_open",
    "document_observe",
}


def serve(surface: EvaluationSurface, *, read_only: bool = False) -> None:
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
                "serverInfo": {"name": "evaluation", "version": "0.1"},
                "instructions": (
                    "Authorized directory discovery, file reading, document open, "
                    "and observation. Unauthorized directories, research documentation, "
                    "repository files, and answer files are refused."
                    if read_only
                    else
                    "Authorized directory discovery, document open, window binding, "
                    "observation, compound cell entry, controlled export, and independent "
                    "verification. Unauthorized directories, research documentation, "
                    "repository files, and answer files are refused."
                ),
            }
        elif method == "ping":
            reply["result"] = {}
        elif method == "tools/list":
            tools = [
                tool
                for tool in TOOLS
                if not read_only or tool.get("name") in READ_ONLY_TOOLS
            ]
            reply["result"] = {"tools": tools}
        elif method == "tools/call":
            name = str(params.get("name") or "")
            arguments = params.get("arguments") or {}
            if read_only and name not in READ_ONLY_TOOLS:
                text = "outcome: not_started\nThat tool is not authorized for this session.\n"
            else:
                text = surface.handle(name, arguments if isinstance(arguments, dict) else {})
            is_error = (
                "outcome: not_started" in text
                or "outcome: unknown" in text
                or "outcome: dispatched_unverified" in text
            )
            reply["result"] = {"content": [{"type": "text", "text": text}], "isError": is_error}
        else:
            reply["error"] = {"code": -32601, "message": "Method not found"}
        sys.stdout.write(json.dumps(reply) + "\n")
        sys.stdout.flush()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True)
    parser.add_argument("--adapter", required=True)
    parser.add_argument("--read-only", action="store_true")
    parser.add_argument("adapter_args", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    config = json.loads(Path(args.config).read_text(encoding="utf-8"))
    adapter_argv = [sys.executable, "-I", args.adapter] + [
        item for item in args.adapter_args if item != "--"
    ]
    adapter = AdapterProcess(adapter_argv)
    try:
        desktop = LiveDesktop(adapter, str(config.get("app") or "Numbers"))
        surface = EvaluationSurface.from_config(config, desktop=desktop)
        surface.lifecycle.export_runner = numbers_export_runner
        serve(surface, read_only=args.read_only)
    finally:
        adapter.close()


if __name__ == "__main__":
    main()
