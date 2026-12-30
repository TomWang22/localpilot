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
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

from desktop_dispatch_gate import AdapterProcess
from localpilot.evaluation_surface import EvaluationSurface
from localpilot.numbers_live import numbers_export_runner


class LiveDesktop:
    def __init__(self, adapter: AdapterProcess, app: str) -> None:
        self.adapter = adapter
        self.app = app

    def open_document(self, path: Path) -> None:
        completed = subprocess.run(
            ["open", "-a", self.app, str(path)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            check=False,
        )
        if completed.returncode != 0:
            raise RuntimeError(completed.stderr.strip() or "Document open failed.")

    def list_windows(self, app: str) -> list[dict[str, str]]:
        script = (
            f'tell application "System Events"\n'
            f'  if not (exists process "{app}") then return ""\n'
            f'  set output to ""\n'
            f'  tell process "{app}"\n'
            f'    set pidValue to unix id\n'
            f'    repeat with w in windows\n'
            "      set output to output & pidValue & tab & "
            "(id of w) & tab & (name of w) & linefeed\n"
            f'    end repeat\n'
            f'  end tell\n'
            f'  return output\n'
            f'end tell\n'
        )
        completed = subprocess.run(
            ["osascript", "-e", script],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            check=False,
        )
        windows: list[dict[str, str]] = []
        for line in (completed.stdout or "").splitlines():
            parts = line.split("\t")
            if len(parts) != 3:
                continue
            windows.append(
                {
                    "app": app,
                    "pid": parts[0],
                    "window_id": parts[1],
                    "title": parts[2],
                }
            )
        return windows

    def handle(self, name: str, arguments: dict) -> str:
        mapped = "observe" if name == "observe" else name
        return self.adapter.handle(mapped, arguments)


TOOLS = [
    {
        "name": "files_list",
        "description": "List an authorized directory.",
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
        "description": "Observe the bound document window.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "rows": {"type": "string"},
                "within": {"type": "string"},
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
        "description": "Enter one authorized cell with the verified compound GUI transaction.",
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


def serve(surface: EvaluationSurface) -> None:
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
                    "Authorized directory discovery, document open, window binding, "
                    "observation, compound cell entry, controlled export, and independent "
                    "verification. Unauthorized directories, research documentation, "
                    "repository files, and answer files are refused."
                ),
            }
        elif method == "ping":
            reply["result"] = {}
        elif method == "tools/list":
            reply["result"] = {"tools": TOOLS}
        elif method == "tools/call":
            name = str(params.get("name") or "")
            arguments = params.get("arguments") or {}
            text = surface.handle(name, arguments if isinstance(arguments, dict) else {})
            is_error = "outcome: not_started" in text or "outcome: unknown" in text
            reply["result"] = {"content": [{"type": "text", "text": text}], "isError": is_error}
        else:
            reply["error"] = {"code": -32601, "message": "Method not found"}
        sys.stdout.write(json.dumps(reply) + "\n")
        sys.stdout.flush()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True)
    parser.add_argument("--adapter", required=True)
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
        serve(surface)
    finally:
        adapter.close()


if __name__ == "__main__":
    main()
