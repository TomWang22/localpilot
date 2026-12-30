"""Generic document open, window bind, observation, and target authorization."""

from __future__ import annotations

import hashlib
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from xlsx_fixture import write_xlsx


HEADERS = ["item", "quantity", "location"]
EMPTY_ROW = ["", "", ""]


def observation_text(*, observation_id: str, row: str, values: dict[str, str], window: str) -> str:
    lines = [
        f"Numbers: {window}",
        "operation_id: op-obs",
        "outcome: verified_success",
        f"observation: {observation_id}",
    ]
    for index, header in enumerate(HEADERS):
        col = chr(ord("A") + index)
        value = header if row == "1" else values.get(col, "")
        if row == "1":
            value = header
        if value:
            lines.append(f'  element_id={10 + index} AXCell "{value}" table_row={row} table_col={col}')
        else:
            lines.append(f"  element_id={10 + index} AXCell (no text) table_row={row} table_col={col}")
    return "\n".join(lines) + "\n"


class FakeDesktop:
    def __init__(self) -> None:
        self.windows: list[dict[str, str]] = []
        self.opened: list[str] = []
        self.closed = True
        self.row_values = {"2": {"A": "", "B": "", "C": ""}}
        self.editor_open = False
        self.editor_text = ""
        self.editor_owned = False
        self.committed_b = ""
        self.observation_n = 0
        self.calls: list[tuple[str, dict]] = []
        self.window_title: str | None = None
        self.list_error: str | None = None

    def open_document(self, path: Path) -> None:
        self.opened.append(str(path))
        self.closed = False
        title = self.window_title or path.stem
        opened = {
            "app": "Numbers",
            "pid": "4242",
            "window_id": "9001",
            "title": title,
        }
        existing = [item for item in self.windows if item.get("window_id") != "9001"]
        self.windows = existing + [opened]

    def list_windows(self, app: str) -> list[dict[str, str]]:
        if self.list_error:
            raise RuntimeError(self.list_error)
        return [dict(item) for item in self.windows if item["app"] == app]

    def handle(self, name: str, arguments: dict) -> str:
        self.calls.append((name, dict(arguments)))
        if name == "observe":
            self.observation_n += 1
            window = str(arguments.get("window") or "")
            row = str(arguments.get("rows") or "2")
            values = dict(self.row_values.get(row) or {})
            if row == "2":
                values["B"] = self.committed_b
            text = observation_text(
                observation_id=f"s{self.observation_n:08d}",
                row=row,
                values=values,
                window=window,
            )
            if self.editor_open and row == "2":
                extra = [
                    "Inline editor open in cell table_row=2 table_col=B.",
                    f'   element_id=40 AXTextArea "{self.editor_text}" table_row=2 table_col=B selected'
                    if self.editor_text
                    else "   element_id=40 AXTextArea (no text) table_row=2 table_col=B selected",
                ]
                text = text.replace(
                    'AXCell (no text) table_row=2 table_col=B',
                    'AXCell "Is Editing" table_row=2 table_col=B selected',
                )
                if self.committed_b:
                    text = text.replace(
                        f'AXCell "{self.committed_b}" table_row=2 table_col=B',
                        'AXCell "Is Editing" table_row=2 table_col=B selected',
                    )
                text += "\n".join(extra) + "\n"
            return text
        do = str(arguments.get("do") or "")
        if do in {"type", "key"} and not self.editor_owned:
            return "operation_id: op-unowned\noutcome: not_started\nOpen this element with double_click first.\n"
        if do == "double_click":
            self.editor_open = True
            self.editor_owned = True
            self.editor_text = self.committed_b
        elif do == "type":
            self.editor_text = str(arguments.get("text") or "")
        elif do == "key" and str(arguments.get("key") or "") == "cmd+a":
            pass
        elif do == "key" and str(arguments.get("key") or "") == "return":
            self.committed_b = self.editor_text
            self.editor_open = False
            self.editor_owned = False
            self.editor_text = ""
        return f"operation_id: op-{do}\noutcome: verified_success\n{do} dispatched: yes\n"


class DocumentLifecycleTests(unittest.TestCase):
    def setUp(self) -> None:
        from localpilot.document_lifecycle import DocumentLifecycle
        from localpilot.scoped_files import ScopedFilesystem

        self.tmp = Path(tempfile.mkdtemp())
        self.authorized = self.tmp / "authorized"
        self.documents = self.authorized / "documents"
        self.sources = self.authorized / "sources"
        self.working_dir = self.tmp / "working"
        self.unauthorized = self.tmp / "unauthorized"
        self.answers = self.tmp / "answers"
        self.documents.mkdir(parents=True)
        self.sources.mkdir(parents=True)
        self.working_dir.mkdir(parents=True)
        self.unauthorized.mkdir(parents=True)
        self.answers.mkdir(parents=True)
        (self.sources / "SAMPLE-TASK.txt").write_text("item=widget\nquantity=4\n", encoding="utf-8")
        self.original = self.documents / "Capability-Register.xlsx"
        write_xlsx(self.original, [HEADERS, EMPTY_ROW])
        write_xlsx(self.unauthorized / "Other.xlsx", [HEADERS, EMPTY_ROW])
        self.working = self.working_dir / "Capability-Register-WORKING.xlsx"
        self.original_hash = hashlib.sha256(self.original.read_bytes()).hexdigest()
        self.desktop = FakeDesktop()
        files = ScopedFilesystem(
            allow_roots=[self.authorized, self.working_dir],
            deny_roots=[self.unauthorized, self.answers, ROOT / "docs" / "research", ROOT],
            deny_names={"expected.json", "expected-after-eval.json"},
        )
        self.lifecycle = DocumentLifecycle(
            files=files,
            desktop=self.desktop,
            app="Numbers",
            approved_documents=[self.original],
            working_path=self.working,
            original_path=self.original,
            original_sha256=self.original_hash,
            header_row="1",
        )

    def test_opens_authorized_document_from_closed_state_and_binds_window(self) -> None:
        self.assertTrue(self.desktop.closed)
        binding = self.lifecycle.open_document("documents/Capability-Register.xlsx")
        self.assertEqual(self.desktop.opened, [str(self.original.resolve())])
        self.assertEqual(binding["title"], "Capability-Register")
        self.assertEqual(binding["window_id"], "9001")
        self.assertEqual(binding["pid"], "4242")
        self.assertEqual(self.lifecycle.binding["title"], "Capability-Register")

    def test_open_does_not_bind_unrelated_restored_window_by_substring(self) -> None:
        self.desktop.window_title = "Capability-Register 2"
        self.desktop.closed = False
        self.desktop.windows = [
            {
                "app": "Numbers",
                "pid": "1111",
                "window_id": "7001",
                "title": "Capability-Register-WORKING",
            }
        ]
        binding = self.lifecycle.open_document("documents/Capability-Register.xlsx")
        self.assertEqual(binding["title"], "Capability-Register 2")
        self.assertEqual(binding["window_id"], "9001")
        self.assertNotEqual(binding["window_id"], "7001")

    def test_open_refuses_to_bind_only_a_substring_restored_window(self) -> None:
        self.desktop.window_title = "Capability-Register-WORKING"
        with self.assertRaises(Exception) as raised:
            self.lifecycle.open_document("documents/Capability-Register.xlsx")
        self.assertIn("No matching application window was found after open.", str(raised.exception))
        self.assertIsNone(self.lifecycle.binding)

    def test_open_binds_numbers_duplicate_title_for_the_opened_workbook(self) -> None:
        self.desktop.window_title = "Capability-Register 2"
        self.desktop.closed = False
        self.desktop.windows = [
            {
                "app": "Numbers",
                "pid": "1111",
                "window_id": "7001",
                "title": "Capability-Register-WORKING",
            }
        ]
        binding = self.lifecycle.open_document("documents/Capability-Register.xlsx")
        self.assertEqual(binding["title"], "Capability-Register 2")
        self.assertEqual(binding["window_id"], "9001")

    def test_refuses_to_open_unauthorized_document(self) -> None:
        with self.assertRaises(PermissionError):
            self.lifecycle.open_document(str(self.unauthorized / "Other.xlsx"))
        self.assertEqual(self.desktop.opened, [])

    def test_observes_the_bound_document_window(self) -> None:
        self.lifecycle.open_document("documents/Capability-Register.xlsx")
        reply = self.lifecycle.observe(rows="1")
        self.assertIn("outcome: verified_success", reply)
        self.assertIn('AXCell "item" table_row=1 table_col=A', reply)
        observe_calls = [args for name, args in self.desktop.calls if name == "observe"]
        self.assertEqual(observe_calls[-1]["window"], "Capability-Register")
        self.assertEqual(observe_calls[-1]["app"], "Numbers")

    def test_dynamic_target_authorization_requires_observation(self) -> None:
        self.lifecycle.open_document("documents/Capability-Register.xlsx")
        with self.assertRaises(PermissionError):
            self.lifecycle.authorize_target(table_row="2", table_col="B", value="4")

    def test_authorizes_observed_data_cell_and_refuses_header_row(self) -> None:
        self.lifecycle.open_document("documents/Capability-Register.xlsx")
        self.lifecycle.observe(rows="2")
        target = self.lifecycle.authorize_target(table_row="2", table_col="B", value="4")
        self.assertEqual(target["table_row"], "2")
        self.assertEqual(target["table_col"], "B")
        self.assertEqual(target["value"], "4")
        self.assertEqual(target["window"], "Capability-Register")
        with self.assertRaises(PermissionError):
            self.lifecycle.authorize_target(table_row="1", table_col="B", value="quantity")

    def test_enter_cell_reuses_compound_gui_transaction(self) -> None:
        self.lifecycle.open_document("documents/Capability-Register.xlsx")
        self.lifecycle.observe(rows="2")
        self.lifecycle.authorize_target(table_row="2", table_col="B", value="4")
        reply = self.lifecycle.enter_cell(table_row="2", table_col="B", value="4")
        self.assertIn("outcome: verified_success", reply)
        self.assertEqual(self.desktop.committed_b, "4")
        actions = [args.get("do") for name, args in self.desktop.calls if name == "act"]
        self.assertEqual(actions, ["double_click", "type", "key"])

    def test_enter_cell_observes_and_authorizes_internally(self) -> None:
        self.lifecycle.open_document("documents/Capability-Register.xlsx")
        reply = self.lifecycle.enter_cell(table_row="2", table_col="B", value="4")
        self.assertIn("outcome: verified_success", reply)
        self.assertEqual(self.desktop.committed_b, "4")
        observe_calls = [args for name, args in self.desktop.calls if name == "observe"]
        self.assertTrue(observe_calls)
        self.assertEqual(observe_calls[0]["within"], "AXTable")
        self.assertEqual(observe_calls[0]["rows"], "2")

    def test_enter_cell_still_refuses_header_row(self) -> None:
        self.lifecycle.open_document("documents/Capability-Register.xlsx")
        with self.assertRaises(PermissionError):
            self.lifecycle.enter_cell(table_row="1", table_col="B", value="quantity")
        self.assertEqual(self.desktop.committed_b, "")

    def test_observe_and_export_follow_title_change_of_the_bound_window(self) -> None:
        self.desktop.window_title = "Capability-Register 2"
        binding = self.lifecycle.open_document("documents/Capability-Register.xlsx")
        self.assertEqual(binding["window_id"], "9001")
        self.assertEqual(binding["title"], "Capability-Register 2")
        for item in self.desktop.windows:
            if item.get("window_id") == "9001":
                item["title"] = "Untitled 2"
        reply = self.lifecycle.observe(rows="1")
        self.assertIn("outcome: verified_success", reply)
        observe_calls = [args for name, args in self.desktop.calls if name == "observe"]
        self.assertEqual(observe_calls[-1]["window"], "Untitled 2")
        self.assertEqual(self.lifecycle.binding["window_id"], "9001")
        self.assertEqual(self.lifecycle.binding["title"], "Untitled 2")

        def runner(document_name: str, destination: Path) -> None:
            self.assertEqual(document_name, "Untitled 2")
            write_xlsx(destination, [HEADERS, ["widget", "4", ""]])

        self.lifecycle.export_runner = runner
        result = self.lifecycle.export()
        self.assertTrue(result.ok)

    def test_title_change_does_not_rebind_a_different_window(self) -> None:
        self.lifecycle.open_document("documents/Capability-Register.xlsx")
        self.desktop.windows = [
            {
                "app": "Numbers",
                "pid": "1111",
                "window_id": "7001",
                "title": "Capability-Register-WORKING",
            },
            {
                "app": "Numbers",
                "pid": "4242",
                "window_id": "9002",
                "title": "Untitled 2",
            },
        ]
        with self.assertRaises(Exception) as raised:
            self.lifecycle.observe(rows="1")
        self.assertIn("bound", str(raised.exception).lower())
        self.assertEqual(self.lifecycle.binding["window_id"], "9001")

    def test_unplanned_overwrite_of_an_occupied_cell_is_refused(self) -> None:
        self.lifecycle.open_document("documents/Capability-Register.xlsx")
        first = self.lifecycle.enter_cell(table_row="2", table_col="B", value="4")
        self.assertIn("outcome: verified_success", first)
        refused = self.lifecycle.enter_cell(table_row="2", table_col="B", value="9")
        self.assertIn("outcome: not_started", refused)
        self.assertIn("already contains a different committed value", refused)
        self.assertEqual(self.desktop.committed_b, "4")

    def test_planned_overwrite_of_an_occupied_cell_is_allowed(self) -> None:
        self.lifecycle.open_document("documents/Capability-Register.xlsx")
        first = self.lifecycle.enter_cell(table_row="2", table_col="B", value="4")
        self.assertIn("outcome: verified_success", first)
        updated = self.lifecycle.enter_cell(
            table_row="2",
            table_col="B",
            value="9",
            allow_overwrite=True,
        )
        self.assertIn("outcome: verified_success", updated)
        self.assertEqual(self.desktop.committed_b, "9")

    def test_open_does_not_bind_an_untitled_window(self) -> None:
        self.desktop.window_title = "Untitled 2"
        with self.assertRaises(Exception) as raised:
            self.lifecycle.open_document("documents/Capability-Register.xlsx")
        self.assertIn("No matching application window was found after open.", str(raised.exception))
        self.assertIsNone(self.lifecycle.binding)

    def test_controlled_export_and_independent_verification(self) -> None:
        self.lifecycle.open_document("documents/Capability-Register.xlsx")

        def runner(document_name: str, destination: Path) -> None:
            self.assertEqual(document_name, "Capability-Register")
            write_xlsx(destination, [HEADERS, ["widget", "4", ""]])

        self.lifecycle.export_runner = runner
        result = self.lifecycle.export()
        self.assertTrue(result.ok)
        self.assertEqual(hashlib.sha256(self.original.read_bytes()).hexdigest(), self.original_hash)
        failures = self.lifecycle.verify_saved_row(
            2,
            {"item": "widget", "quantity": "4", "location": ""},
        )
        self.assertEqual(failures, [])
        wrong = self.lifecycle.verify_saved_row(
            2,
            {"item": "widget", "quantity": "9", "location": ""},
        )
        self.assertTrue(wrong)
