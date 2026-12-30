"""Reusable execution path must not depend on teaching workbook titles or row 3."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))


def observation(
    *,
    observation_id: str,
    row: str,
    committed: str = "",
    window: str,
    editor_open: bool = False,
    editor_text: str = "",
) -> str:
    if editor_open:
        b_line = f'  element_id=38 AXCell "Is Editing" table_row={row} table_col=B selected'
    elif committed:
        b_line = f'  element_id=38 AXCell "{committed}" table_row={row} table_col=B'
    else:
        b_line = f"  element_id=38 AXCell (no text) table_row={row} table_col=B"
    lines = [
        f"Numbers: {window}",
        "operation_id: op-obs",
        "outcome: verified_success",
        f"observation: {observation_id}",
        f'  element_id=37 AXCell "widget" table_row={row} table_col=A',
        b_line,
    ]
    if editor_open:
        lines.insert(3, f"Inline editor open in cell table_row={row} table_col=B.")
        if editor_text:
            lines.append(
                f'   element_id=40 AXTextArea "{editor_text}" table_row={row} table_col=B selected'
            )
        else:
            lines.append(f"   element_id=40 AXTextArea (no text) table_row={row} table_col=B selected")
    return "\n".join(lines) + "\n"


class FakeGui:
    def __init__(self, window: str, row: str) -> None:
        self.window = window
        self.row = row
        self.committed = ""
        self.editor_open = False
        self.editor_text = ""
        self.editor_owned = False
        self.observation_n = 0
        self.calls: list[tuple[str, dict]] = []

    def handle(self, name: str, arguments: dict) -> str:
        self.calls.append((name, dict(arguments)))
        if name == "observe":
            self.observation_n += 1
            return observation(
                observation_id=f"s{self.observation_n:08d}",
                row=self.row,
                committed="" if self.editor_open else self.committed,
                window=str(arguments.get("window") or ""),
                editor_open=self.editor_open,
                editor_text=self.editor_text,
            )
        do = str(arguments.get("do") or "")
        if do == "double_click":
            self.editor_open = True
            self.editor_owned = True
        elif do == "type":
            self.editor_text = str(arguments.get("text") or "")
        elif do == "key":
            self.committed = self.editor_text
            self.editor_open = False
        return f"operation_id: op-{do}\noutcome: verified_success\n"

    def observe_windows(self) -> list[str]:
        return [str(args.get("window") or "") for name, args in self.calls if name == "observe"]


class GenericExecutionTests(unittest.TestCase):
    def test_enter_cell_observes_the_bound_window_not_a_teaching_title(self) -> None:
        from localpilot.enter_cell import CellEnterTransaction

        gui = FakeGui("Capability-Register", "4")
        target = {
            "action": "enter",
            "window": "Capability-Register",
            "table_row": "4",
            "table_col": "B",
            "value": "12",
        }
        reply = CellEnterTransaction(gui, target).enter_cell(
            {"table_row": "4", "table_col": "B", "value": "12"}
        )
        self.assertIn("outcome: verified_success", reply)
        self.assertEqual(gui.committed, "12")
        self.assertTrue(gui.observe_windows())
        self.assertTrue(all(window == "Capability-Register" for window in gui.observe_windows()))
        self.assertNotIn("New-Hire-Onboarding-Register-WORKING", gui.observe_windows())

    def test_enter_cell_does_not_default_to_row_3(self) -> None:
        from localpilot.enter_cell import CellEnterTransaction

        gui = FakeGui("Capability-Register", "4")
        target = {
            "action": "enter",
            "window": "Capability-Register",
            "table_col": "B",
            "value": "12",
        }
        reply = CellEnterTransaction(gui, target).enter_cell(
            {"table_row": "4", "table_col": "B", "value": "12"}
        )
        self.assertIn("outcome: not_started", reply)

    def test_saved_row_verification_uses_the_requested_row(self) -> None:
        import tempfile

        from localpilot.numbers_live import LiveRegisterObserver
        from xlsx_fixture import write_xlsx

        sys.path.insert(0, str(Path(__file__).resolve().parent))
        tmp = Path(tempfile.mkdtemp())
        path = tmp / "Capability-Register-WORKING.xlsx"
        write_xlsx(path, [["item", "quantity"], ["widget", "4"]])
        observer = LiveRegisterObserver(lambda _rows: "", working_path=path, saved_row=2)
        row = observer.read_saved_row()
        self.assertEqual(row["item"], "widget")
        self.assertEqual(row["quantity"], "4")

    def test_cell_entry_prompt_uses_supplied_window_and_row(self) -> None:
        from localpilot.execution import cell_entry_prompt

        prompt = cell_entry_prompt(
            {"table_col": "B", "header": "quantity", "value": "4"},
            window="Capability-Register",
            table_row="2",
        )
        self.assertIn("Capability-Register", prompt)
        self.assertIn("table_row=2", prompt)
        self.assertNotIn("New-Hire-Onboarding-Register-WORKING", prompt)
        self.assertNotIn("row-3", prompt)
        self.assertNotIn("TEACH-002", prompt)
