"""Generic document open, window binding, observation, and target authorization.

Opening is limited to approved existing documents. Observation and cell entry
bind to the resulting application window. Spreadsheet cells are not written
through document APIs.
"""

from __future__ import annotations

import json
import re
import time
from pathlib import Path
from typing import Any, Callable, Protocol

from localpilot.dispatch_gate import CellDispatchGate
from localpilot.enter_cell import is_formula
from localpilot.register import parse_observation_cells, saved_row_failures
from localpilot.save_export import ControlledWorkbookExport, ExportResult, sha256_file
from localpilot.scoped_files import ScopedFilesystem

ExportRunner = Callable[[str, Path], None]
_DUPLICATE_TITLE = re.compile(r"^(.+) ([1-9][0-9]*)$")


def title_identifies_document(title: str, stem: str) -> bool:
    """True when a window title positively identifies the opened workbook.

    Matching is limited to the opened stem, the stem with a spreadsheet
    suffix, and Numbers duplicate titles of the form ``stem N``. Substring
    matches such as a restored ``stem-WORKING`` title are not accepted.
    """
    observed = str(title or "").strip()
    expected = str(stem or "").strip()
    if not observed or not expected:
        return False
    names = {expected, f"{expected}.xlsx", f"{expected}.numbers"}
    if observed in names:
        return True
    match = _DUPLICATE_TITLE.match(observed)
    return bool(match and match.group(1) in names)


class LifecycleFailure(RuntimeError):
    def __init__(self, message: str, *, outcome: str) -> None:
        super().__init__(message)
        self.outcome = outcome


class DesktopPort(Protocol):
    def open_document(self, path: Path) -> None: ...
    def list_windows(self, app: str) -> list[dict[str, str]]: ...
    def handle(self, name: str, arguments: dict[str, Any]) -> str: ...


class DocumentLifecycle:
    def __init__(
        self,
        *,
        files: ScopedFilesystem,
        desktop: DesktopPort,
        app: str,
        approved_documents: list[Path],
        working_path: Path,
        original_path: Path,
        original_sha256: str,
        header_row: str = "1",
        preserved_cols: list[str] | None = None,
        export_runner: ExportRunner | None = None,
        on_binding_refresh: Callable[[dict[str, str]], None] | None = None,
    ) -> None:
        self.files = files
        self.desktop = desktop
        self.app = app
        self.approved_documents = [Path(path).resolve() for path in approved_documents]
        self.working_path = Path(working_path)
        self.original_path = Path(original_path)
        self.original_sha256 = original_sha256
        self.header_row = str(header_row)
        self.preserved_cols = list(preserved_cols or [])
        self.export_runner = export_runner
        self.on_binding_refresh = on_binding_refresh
        self.binding: dict[str, str] | None = None
        self.latest_observation = ""
        self.observed_cells: dict[tuple[str, str], str] = {}
        self.target: dict[str, Any] = {"action": "none"}
        self.gate = CellDispatchGate(self.desktop, self.target)

    def open_document(self, path: str) -> dict[str, str]:
        resolved = self.files.resolve_authorized(path, expect_dir=False)
        if resolved not in self.approved_documents:
            raise PermissionError("That document is not approved for opening.")
        if sha256_file(self.original_path) != self.original_sha256:
            raise PermissionError("The original document hash changed before open.")
        previously_open: list[dict[str, str]] = []
        try:
            previously_open = self.desktop.list_windows(self.app)
        except RuntimeError:
            previously_open = []
        try:
            self.desktop.open_document(resolved)
        except RuntimeError as exc:
            if self._open_was_dispatched():
                raise LifecycleFailure(
                    self._dispatch_reason(str(exc)),
                    outcome="dispatched_unverified",
                ) from exc
            raise
        last_error = "No matching application window was found after open."
        for _ in range(10):
            try:
                return self.bind_window(
                    expected_title=resolved.stem,
                    previously_open=previously_open,
                )
            except RuntimeError as exc:
                last_error = str(exc)
                if self._enumeration_failed(last_error):
                    raise LifecycleFailure(
                        self._dispatch_reason(last_error),
                        outcome="dispatched_unverified",
                    ) from exc
                time.sleep(0.4)
        raise LifecycleFailure(
            self._dispatch_reason(last_error),
            outcome="dispatched_unverified",
        )

    def _dispatch_reason(self, message: str) -> str:
        last_open = getattr(self.desktop, "last_open", None)
        if not isinstance(last_open, dict) or not last_open:
            return message
        return message + "\n" + json.dumps(last_open, sort_keys=True)

    def _open_was_dispatched(self) -> bool:
        last_open = getattr(self.desktop, "last_open", None)
        if isinstance(last_open, dict) and last_open.get("returncode") == 0:
            return True
        opened = getattr(self.desktop, "opened", None)
        return bool(opened)

    def _enumeration_failed(self, message: str) -> bool:
        lowered = message.lower()
        return (
            "enumeration" in lowered
            or "assistive" in lowered
            or "idle timeout" in lowered
        )

    def bind_window(
        self,
        *,
        expected_title: str | None = None,
        previously_open: list[dict[str, str]] | None = None,
    ) -> dict[str, str]:
        windows = self.desktop.list_windows(self.app)
        if expected_title:
            windows = [
                item
                for item in windows
                if title_identifies_document(str(item.get("title") or ""), expected_title)
            ]
            if previously_open is not None:
                previous_ids = {str(item.get("window_id") or "") for item in previously_open}
                newly_opened = [
                    item
                    for item in windows
                    if str(item.get("window_id") or "") not in previous_ids
                ]
                if newly_opened:
                    windows = newly_opened
        if not windows:
            raise RuntimeError("No matching application window was found after open.")
        if len(windows) > 1:
            raise RuntimeError("More than one matching application window is open.")
        window = windows[0]
        self.binding = {
            "app": str(window.get("app") or self.app),
            "pid": str(window.get("pid") or ""),
            "window_id": str(window.get("window_id") or ""),
            "title": str(window.get("title") or ""),
        }
        self.latest_observation = ""
        self.observed_cells = {}
        self.target = {"action": "none"}
        self.gate = CellDispatchGate(self.desktop, self.target)
        return dict(self.binding)

    def refresh_binding(self) -> dict[str, str]:
        """Keep the originally bound pid and window id, then refresh the current title.

        Initial bind still requires a positive authorized-document title. After
        that bind, identity is the process and window id. A later title change
        on that same window is accepted. A missing window, a different window
        id, or a different process is refused even if another title matches.
        """
        binding = self._require_binding()
        try:
            windows = self.desktop.list_windows(binding["app"])
        except RuntimeError as exc:
            raise LifecycleFailure(str(exc), outcome="unknown") from exc
        matched = [
            item
            for item in windows
            if str(item.get("window_id") or "") == binding["window_id"]
            and str(item.get("pid") or "") == binding["pid"]
        ]
        if len(matched) != 1:
            raise LifecycleFailure(
                "The bound document window is closed or changed.",
                outcome="not_started",
            )
        title = str(matched[0].get("title") or "").strip()
        if not title:
            raise LifecycleFailure(
                "The bound document window is closed or changed.",
                outcome="not_started",
            )
        if title != binding["title"]:
            binding["title"] = title
            if str(self.target.get("action") or "") == "enter":
                self.target["window"] = title
            if self.on_binding_refresh is not None:
                self.on_binding_refresh(dict(binding))
        return dict(binding)

    def observe(self, *, rows: str | None = None, within: str = "AXTable") -> str:
        del within
        binding = self.refresh_binding()
        arguments = {
            "app": binding["app"],
            "window": binding["title"],
            "within": "AXTable",
        }
        if rows:
            arguments["rows"] = rows
        reply = self.desktop.handle("observe", arguments)
        self.latest_observation = reply
        self.observed_cells.update(parse_observation_cells(reply))
        return reply

    def authorize_target(
        self,
        *,
        table_row: str,
        table_col: str,
        value: str,
        allow_overwrite: bool = False,
    ) -> dict[str, Any]:
        binding = self.refresh_binding()
        row = str(table_row)
        col = str(table_col)
        intended = str(value)
        if not self.latest_observation:
            raise PermissionError("Observe the bound document before authorizing a target.")
        if row == self.header_row:
            raise PermissionError("The header row cannot be authorized for entry.")
        if col in self.preserved_cols:
            raise PermissionError("That column is preserved.")
        if (row, col) not in self.observed_cells:
            raise PermissionError("The requested cell was not independently observed.")
        if is_formula(intended):
            raise PermissionError("formula values are not authorized.")
        if intended == "":
            raise PermissionError("An authorized entry value is required.")
        self.target = {
            "action": "enter",
            "app": binding["app"],
            "window": binding["title"],
            "table_row": row,
            "table_col": col,
            "value": intended,
            "preserved_cols": list(self.preserved_cols),
            "allow_overwrite": bool(allow_overwrite),
        }
        self.gate = CellDispatchGate(self.desktop, self.target)
        return dict(self.target)

    def enter_cell(
        self,
        *,
        table_row: str,
        table_col: str,
        value: str,
        allow_overwrite: bool = False,
    ) -> str:
        self._require_binding()
        self.observe(rows=str(table_row))
        self.authorize_target(
            table_row=table_row,
            table_col=table_col,
            value=value,
            allow_overwrite=allow_overwrite,
        )
        return self.gate.handle(
            "enter_cell",
            {"table_row": table_row, "table_col": table_col, "value": value},
        )

    def export(self) -> ExportResult:
        binding = self.refresh_binding()
        if self.export_runner is None:
            return ExportResult(ok=False, reason="No export runner is configured.")
        exporter = ControlledWorkbookExport(
            document_name=binding["title"],
            working_path=self.working_path,
            original_path=self.original_path,
            original_sha256=self.original_sha256,
            runner=self.export_runner,
        )
        return exporter.export()

    def verify_saved_row(self, row_number: int, expected: dict[str, str]) -> list[str]:
        headers = list(expected.keys())
        return saved_row_failures(
            self.working_path,
            int(row_number),
            {"headers": headers, "row": expected},
        )

    def _require_binding(self) -> dict[str, str]:
        if not self.binding:
            raise PermissionError("No application window is bound.")
        return self.binding
