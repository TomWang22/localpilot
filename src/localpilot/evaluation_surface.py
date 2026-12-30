"""Evaluation tool surface for generic filesystem and document lifecycle tools."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from localpilot.document_lifecycle import DesktopPort, DocumentLifecycle, LifecycleFailure
from localpilot.save_export import sha256_file
from localpilot.scoped_files import ScopedFilesystem


def _ok(text: str) -> str:
    if text.startswith("outcome:"):
        return text
    return f"outcome: verified_success\n{text}"


def _refuse(reason: str) -> str:
    return f"outcome: not_started\n{reason}\n"


def _outcome(outcome: str, reason: str) -> str:
    return f"outcome: {outcome}\n{reason}\n"


class EvaluationSurface:
    def __init__(self, files: ScopedFilesystem, lifecycle: DocumentLifecycle) -> None:
        self.files = files
        self.lifecycle = lifecycle

    @classmethod
    def from_config(cls, config: dict[str, Any], *, desktop: DesktopPort) -> "EvaluationSurface":
        allow_roots = [Path(item) for item in config.get("allow_roots") or []]
        deny_roots = [Path(item) for item in config.get("deny_roots") or []]
        deny_names = {str(item) for item in config.get("deny_names") or []}
        files = ScopedFilesystem(
            allow_roots=allow_roots,
            deny_roots=deny_roots,
            deny_names=deny_names,
        )
        original = Path(str(config["original_path"]))
        lifecycle = DocumentLifecycle(
            files=files,
            desktop=desktop,
            app=str(config.get("app") or "Numbers"),
            approved_documents=[Path(item) for item in config.get("approved_documents") or []],
            working_path=Path(str(config["working_path"])),
            original_path=original,
            original_sha256=str(config.get("original_sha256") or sha256_file(original)),
            header_row=str(config.get("header_row") or "1"),
            preserved_cols=[str(item) for item in config.get("preserved_cols") or []],
        )
        return cls(files, lifecycle)

    def handle(self, name: str, arguments: dict[str, Any] | None = None) -> str:
        args = dict(arguments or {})
        try:
            if name == "files_list":
                entries = self.files.list_directory(str(args.get("path") or ""))
                return _ok(json.dumps(entries, indent=2, sort_keys=True) + "\n")
            if name == "files_read":
                return _ok(self.files.read_text(str(args.get("path") or "")))
            if name == "document_open":
                binding = self.lifecycle.open_document(str(args.get("path") or ""))
                return _ok(json.dumps(binding, indent=2, sort_keys=True) + "\n")
            if name == "document_bind":
                binding = self.lifecycle.bind_window(
                    expected_title=str(args.get("title") or "") or None
                )
                return _ok(json.dumps(binding, indent=2, sort_keys=True) + "\n")
            if name == "document_observe":
                return self.lifecycle.observe(
                    rows=str(args.get("rows") or "") or None,
                    within=str(args.get("within") or "AXTable"),
                )
            if name == "document_authorize_target":
                target = self.lifecycle.authorize_target(
                    table_row=str(args.get("table_row") or ""),
                    table_col=str(args.get("table_col") or ""),
                    value=str(args.get("value") or ""),
                )
                return _ok(json.dumps(target, indent=2, sort_keys=True) + "\n")
            if name == "enter_cell":
                return self.lifecycle.enter_cell(
                    table_row=str(args.get("table_row") or ""),
                    table_col=str(args.get("table_col") or ""),
                    value=str(args.get("value") or ""),
                )
            if name == "document_export":
                result = self.lifecycle.export()
                if not result.ok:
                    return _refuse(result.reason or "Controlled export failed.")
                return _ok(result.path + "\n")
            if name == "document_verify":
                expected = args.get("expected") or {}
                if not isinstance(expected, dict):
                    return _refuse("Expected row values must be an object.")
                failures = self.lifecycle.verify_saved_row(
                    int(args.get("row") or 0),
                    {str(key): str(value) for key, value in expected.items()},
                )
                if failures:
                    return _refuse("\n".join(failures))
                return _ok("saved row verified\n")
            return _refuse("Unknown evaluation tool.")
        except PermissionError as exc:
            return _refuse(str(exc))
        except LifecycleFailure as exc:
            return _outcome(exc.outcome, str(exc))
        except Exception as exc:
            return _refuse(str(exc))
