"""Bounded per-cell GUI execution state machine.

The controller owns sequencing and verification. Molty still invokes the
desktop observe and act tools. Transitions are enforced before dispatch.
"""

from __future__ import annotations

import re
from typing import Any

from localpilot.execution import cell_values_match
from localpilot.outcomes import classify_act_outcome

OBSERVATION_RE = re.compile(r"(?:^|\n)observation:\s*(\S+)")
EDITOR_OPEN_RE = re.compile(
    r"Inline editor open in cell table_row=(?P<row>\d+) table_col=(?P<col>[A-Z]+)"
)
EDITOR_TEXT_RE = re.compile(
    r'AXTextArea (?:"(?P<quoted>[^"]*)"|\(no text\)) table_row=(?P<row>\d+) table_col=(?P<col>[A-Z]+)'
)
CELL_RE = re.compile(
    r'AXCell (?:"(?P<quoted>[^"]*)"|\(no text\)) table_row=(?P<row>\d+) table_col=(?P<col>[A-Z]+)'
)
MAX_RECOVERIES = 1


def parse_observation_id(text: str) -> str:
    match = OBSERVATION_RE.search(text or "")
    return match.group(1) if match else ""


def parse_editor_state(text: str) -> dict[str, str]:
    opened = EDITOR_OPEN_RE.search(text or "")
    editor_text = ""
    row = ""
    col = ""
    if opened:
        row = opened.group("row")
        col = opened.group("col")
        for match in EDITOR_TEXT_RE.finditer(text or ""):
            if match.group("row") == row and match.group("col") == col:
                quoted = match.group("quoted")
                editor_text = "" if quoted is None else quoted
                break
    return {
        "open": "yes" if opened else "no",
        "table_row": row,
        "table_col": col,
        "text": editor_text,
    }


def parse_committed_cell(text: str, table_row: str, table_col: str) -> str:
    for match in CELL_RE.finditer(text or ""):
        if match.group("row") == str(table_row) and match.group("col") == str(table_col):
            quoted = match.group("quoted")
            if quoted == "Is Editing":
                return ""
            return "" if quoted is None else quoted
    return ""


class CellExecutionMachine:
    def __init__(self, target: dict[str, Any]) -> None:
        self.target = dict(target)
        self.step = "observe_target"
        self.latest_observation = ""
        self.editor_text = ""
        self.editor_open = False
        self.committed_value = ""
        self.checkpoint_ready = False
        self.needs_reconcile = False
        self.awaiting_readback = False
        self.last_dispatched = ""
        self.recoveries = 0
        self.block_reason = ""

    @property
    def table_row(self) -> str:
        return str(self.target.get("table_row") or "3")

    @property
    def table_col(self) -> str:
        return str(self.target.get("table_col") or "")

    @property
    def intended(self) -> str:
        return str(self.target.get("value") or "")

    def authorize(self, name: str, arguments: dict[str, Any] | None = None) -> str:
        args = arguments or {}
        if name == "observe":
            return ""
        if name != "act":
            return "Only observe and act are permitted for cell execution."
        if self.checkpoint_ready:
            return "The current cell is already independently verified."
        if self.needs_reconcile or self.awaiting_readback:
            return "The current GUI state must be observed before another action."
        do = str(args.get("do") or "")
        if str(args.get("table_row") or "") != self.table_row or str(args.get("table_col") or "") != self.table_col:
            return "The action target is not the current authorized cell."
        observation = str(args.get("observation") or "")
        if not self.latest_observation or observation != self.latest_observation:
            return "That observation is stale. Call observe again."
        if do == "double_click":
            if self.step != "double_click":
                return "double_click is not the current authorized step."
            return ""
        if do == "type":
            if self.step != "type":
                return "type is not the current authorized step."
            if not self.editor_open:
                return "The inline editor is not independently observed as open."
            if str(args.get("text") or "") != self.intended:
                return "The typed text does not match the intended cell value."
            return ""
        if do == "key" and str(args.get("key") or "") == "return":
            if self.step != "return":
                return "Return is not the current authorized step."
            if not cell_values_match(self.editor_text, self.intended):
                return "Return is refused because the editor text does not match the intended value."
            return ""
        return "That desktop action is not authorized for the current cell step."

    def record_observe(self, reply: str) -> None:
        observation = parse_observation_id(reply)
        if observation:
            self.latest_observation = observation
        editor = parse_editor_state(reply)
        self.editor_open = editor["open"] == "yes" and editor["table_col"] == self.table_col
        self.editor_text = editor["text"] if self.editor_open else ""
        self.committed_value = parse_committed_cell(reply, self.table_row, self.table_col)
        self.needs_reconcile = False
        if self.awaiting_readback:
            self._reconcile_dispatch(reply)
            return
        if self.step == "observe_target":
            self.step = "double_click"
            return
        if self.step == "observe_editor" and self.editor_open:
            self.step = "type"
            return
        if self.step == "verify_editor" and cell_values_match(self.editor_text, self.intended):
            self.step = "return"
            return
        if self.step == "verify_commit":
            self._reconcile_dispatch(reply)

    def record_act(self, arguments: dict[str, Any], outcome: str) -> None:
        classified = classify_act_outcome(outcome)
        do = str((arguments or {}).get("do") or "")
        if classified == "pre_dispatch_rejection":
            self.needs_reconcile = True
            self.latest_observation = ""
            return
        if classified == "uncertain":
            self.needs_reconcile = True
            self.awaiting_readback = True
            self.last_dispatched = do
            self.latest_observation = ""
            self.block_reason = "A dispatched desktop operation is uncertain and must be reconciled."
            return
        self.last_dispatched = do
        self.latest_observation = ""
        if classified == "dispatched_unverified":
            self.awaiting_readback = True
            if do == "key":
                self.step = "verify_commit"
            return
        if do == "double_click":
            self.step = "observe_editor"
            return
        if do == "type":
            self.step = "verify_editor"
            return
        if do == "key":
            self.step = "verify_commit"
            self.awaiting_readback = True

    def _reconcile_dispatch(self, reply: str) -> None:
        self.awaiting_readback = False
        if self.last_dispatched == "double_click":
            if self.editor_open:
                self.step = "type"
                return
            self._recover_or_block("The double_click effect was not independently observed.")
            return
        if self.last_dispatched == "type":
            if cell_values_match(self.editor_text, self.intended):
                self.step = "return"
                return
            self._recover_or_block("The typed editor text was not independently verified.")
            return
        if self.last_dispatched == "key":
            if not self.editor_open and cell_values_match(self.committed_value, self.intended):
                self.checkpoint_ready = True
                self.step = "done"
                return
            if self.committed_value and not cell_values_match(self.committed_value, self.intended):
                self.block_reason = "Incorrect committed value after Return."
                return
            self._recover_or_block("Return did not independently commit the intended value.")
            return
        self.needs_reconcile = False

    def _recover_or_block(self, reason: str) -> None:
        if self.recoveries < MAX_RECOVERIES and not self.committed_value:
            self.recoveries += 1
            self.step = "observe_target"
            self.needs_reconcile = False
            return
        self.block_reason = reason
