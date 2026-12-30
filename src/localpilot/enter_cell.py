"""Reusable compound GUI transaction for one authorized spreadsheet cell.

Molty requests desktop__enter_cell. This module owns the verified interaction
sequence and uses the existing bounded desktop adapter for observe and act.
"""

from __future__ import annotations

from typing import Any, Protocol

from localpilot.cell_execution import (
    parse_committed_cell,
    parse_editor_state,
    parse_observation_id,
)
from localpilot.execution import cell_values_match
from localpilot.outcomes import classify_act_outcome


class DesktopPort(Protocol):
    def handle(self, name: str, arguments: dict[str, Any]) -> str: ...


def is_formula(value: str) -> bool:
    return str(value or "").lstrip().startswith("=")


def observe_outcome(reply: str) -> str:
    for line in (reply or "").splitlines():
        if line.startswith("outcome:"):
            return line.split(":", 1)[1].strip()
    return "unknown"


def structured_result(
    *,
    outcome: str,
    table_row: str,
    table_col: str,
    value: str,
    committed: bool,
    editor_open: bool,
    detail: str = "",
) -> str:
    lines = [
        "operation: enter_cell",
        f"outcome: {outcome}",
        f"table_row: {table_row}",
        f"table_col: {table_col}",
        f"value: {value}",
        f"committed: {'yes' if committed else 'no'}",
        f"editor: {'open' if editor_open else 'closed'}",
    ]
    if detail:
        lines.append(detail)
    return "\n".join(lines) + "\n"


class CellEnterTransaction:
    def __init__(
        self,
        downstream: DesktopPort,
        target: dict[str, Any],
        editor_owned: bool = False,
    ) -> None:
        self.downstream = downstream
        self.target = dict(target)
        self.latest_observation = ""
        self.editor_open = False
        self.editor_text = ""
        self.editor_col = ""
        self.committed_value = ""
        self.editor_owned = bool(editor_owned)

    @property
    def table_row(self) -> str:
        return str(self.target.get("table_row") or "")

    @property
    def table_col(self) -> str:
        return str(self.target.get("table_col") or "")

    @property
    def intended(self) -> str:
        return str(self.target.get("value") or "")

    def enter_cell(self, arguments: dict[str, Any] | None = None) -> str:
        args = dict(arguments or {})
        refusal = self._authorize(args)
        if refusal:
            return self._result("not_started", detail=refusal)
        observed = self._observe()
        if observed:
            return observed
        if self._already_committed():
            return self._result("verified_success", detail="The target cell is already independently committed.")
        if self.editor_open and self.editor_col != self.table_col:
            return self._result(
                "not_started",
                detail="An inline editor is open in a different cell.",
            )
        if self.editor_open and not self.editor_owned:
            return self._result(
                "not_started",
                detail="The open editor is not owned by the current lease.",
            )
        if not self.editor_open:
            if self.committed_value and not cell_values_match(self.committed_value, self.intended):
                if not self.target.get("allow_overwrite"):
                    return self._result(
                        "not_started",
                        detail="The target cell already contains a different committed value.",
                    )
            opened = self._dispatch(
                "double_click",
                {
                    "do": "double_click",
                    "observation": self.latest_observation,
                    "table_row": self.table_row,
                    "table_col": self.table_col,
                },
            )
            if opened:
                return opened
            self.editor_owned = True
            observed = self._observe()
            if observed:
                return observed
            if not self.editor_open or self.editor_col != self.table_col:
                self.editor_owned = False
                return self._result(
                    "dispatched_unverified",
                    detail="The inline editor was not independently observed as open in the target cell.",
                )
        if self.editor_text and not cell_values_match(self.editor_text, self.intended):
            if not self.target.get("allow_overwrite"):
                return self._result(
                    "not_started",
                    detail="The open editor text does not match the intended value.",
                )
        if not cell_values_match(self.editor_text, self.intended):
            typed = self._replace_editor_text()
            if typed:
                return typed
        committed = self._dispatch(
            "key",
            {
                "do": "key",
                "key": "return",
                "observation": self.latest_observation,
                "table_row": self.table_row,
                "table_col": self.table_col,
            },
        )
        if committed:
            return committed
        observed = self._observe()
        if observed:
            return observed
        if self._already_committed():
            return self._result("verified_success", detail="The committed cell was independently verified.")
        return self._result(
            "dispatched_unverified",
            detail="Return was dispatched, but the committed cell was not independently verified.",
        )

    def _authorize(self, arguments: dict[str, Any]) -> str:
        if str(self.target.get("action") or "enter") not in {"enter", ""}:
            return "No authorized enter-cell target is published."
        if not self.table_row or not self.table_col or not self.intended:
            return "No authorized enter-cell target is published."
        if str(arguments.get("table_row") or "") != self.table_row:
            return "The requested row is not the current authorized cell."
        if str(arguments.get("table_col") or "") != self.table_col:
            return "The requested column is not the current authorized cell."
        if str(arguments.get("value") or "") != self.intended:
            return "The requested value does not match the persisted plan."
        if is_formula(self.intended) or is_formula(str(arguments.get("value") or "")):
            return "formula values are not authorized."
        preserved = {str(item) for item in (self.target.get("preserved_cols") or [])}
        if self.table_col in preserved:
            return "The preserved cell cannot be entered."
        return ""

    def _observe(self) -> str:
        observe_args = {
            "app": str(self.target.get("app") or "Numbers"),
            "within": "AXTable",
            "rows": self.table_row,
        }
        window = str(self.target.get("window") or "")
        if window:
            observe_args["window"] = window
        reply = self.downstream.handle("observe", observe_args)
        if observe_outcome(reply) != "verified_success":
            return self._result(
                "not_started",
                detail="Independent observation of the target cell failed.",
            )
        self.latest_observation = parse_observation_id(reply)
        editor = parse_editor_state(reply)
        self.editor_open = editor["open"] == "yes"
        self.editor_col = editor["table_col"]
        self.editor_text = editor["text"] if self.editor_open else ""
        self.committed_value = parse_committed_cell(reply, self.table_row, self.table_col)
        if not self.editor_open:
            self.editor_owned = False
        return ""

    def _editor_matches_intended(self) -> bool:
        return bool(self.editor_open) and (
            self.editor_text == self.intended or cell_values_match(self.editor_text, self.intended)
        )

    def _select_all_editor_text(self) -> str:
        selected = self._dispatch(
            "key",
            {
                "do": "key",
                "key": "cmd+a",
                "observation": self.latest_observation,
                "table_row": self.table_row,
                "table_col": self.table_col,
            },
        )
        if selected and "outcome: not_started" in selected:
            return selected
        observed = self._observe()
        if observed:
            return observed
        if not self.editor_open or self.editor_col != self.table_col or not self.editor_owned:
            return self._result(
                "dispatched_unverified",
                detail="Select-all did not leave the owned target editor independently open.",
            )
        return ""

    def _type_into_editor(self, text: str) -> str:
        return self._dispatch(
            "type",
            {
                "do": "type",
                "text": text,
                "observation": self.latest_observation,
                "table_row": self.table_row,
                "table_col": self.table_col,
            },
        )

    def _replace_editor_text(self) -> str:
        if self.editor_text:
            selected = self._select_all_editor_text()
            if selected:
                return selected
        typed = self._type_into_editor(self.intended)
        if typed and "outcome: not_started" in typed:
            return typed
        observed = self._observe()
        if observed:
            return observed
        if self._editor_matches_intended():
            return ""
        recovered = self._recover_incomplete_type()
        if recovered:
            return recovered
        if not self._editor_matches_intended():
            return self._result(
                "dispatched_unverified",
                detail="The typed editor text was not independently verified.",
            )
        return ""

    def _recover_incomplete_type(self) -> str:
        if not self.editor_open or self.editor_col != self.table_col or not self.editor_owned:
            return self._result(
                "unknown",
                detail="Incomplete type delivery could not be recovered because the owned editor was not independently observed.",
            )
        if self.editor_text and self.intended.startswith(self.editor_text) and self.editor_text != self.intended:
            typed = self._type_into_editor(self.intended[len(self.editor_text) :])
        else:
            if self.editor_text:
                selected = self._select_all_editor_text()
                if selected:
                    return selected
            typed = self._type_into_editor(self.intended)
        if typed and "outcome: not_started" in typed:
            return typed
        observed = self._observe()
        if observed:
            return observed
        if self._editor_matches_intended():
            return ""
        return self._result(
            "dispatched_unverified",
            detail="Bounded type recovery did not independently verify the entire editor text.",
        )

    def _dispatch(self, _kind: str, arguments: dict[str, Any]) -> str:
        reply = self.downstream.handle("act", arguments)
        classified = classify_act_outcome(observe_outcome(reply))
        if classified == "pre_dispatch_rejection":
            return self._result("not_started", detail=reply.strip())
        if classified == "uncertain":
            return self._result("unknown", detail=reply.strip())
        return ""

    def _already_committed(self) -> bool:
        return (not self.editor_open) and cell_values_match(self.committed_value, self.intended)

    def _result(self, outcome: str, *, detail: str = "") -> str:
        return structured_result(
            outcome=outcome,
            table_row=self.table_row,
            table_col=self.table_col,
            value=self.intended,
            committed=self._already_committed(),
            editor_open=self.editor_open,
            detail=detail,
        )


def enter_cell_tool() -> dict[str, Any]:
    return {
        "name": "enter_cell",
        "description": (
            "Enter one authorized Numbers cell using the verified GUI transaction. "
            "Provide table_row, table_col, and the authorized value. "
            "The tool observes the target, opens or resumes the editor, verifies "
            "the editor text, commits with Return, and independently verifies the "
            "committed cell. It does not write spreadsheet files."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "table_row": {"type": "string", "description": "Authorized table row."},
                "table_col": {"type": "string", "description": "Authorized table column, such as B."},
                "value": {"type": "string", "description": "Exact authorized value for that cell."},
            },
            "required": ["table_row", "table_col", "value"],
            "additionalProperties": False,
        },
    }
