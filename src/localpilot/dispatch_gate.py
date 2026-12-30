"""Dispatch-time gate in front of the desktop adapter.

Molty still calls observe and act. The gate refuses unauthorized transitions
before the adapter can dispatch them.
"""

from __future__ import annotations

from typing import Any, Protocol

from localpilot.cell_execution import CellExecutionMachine
from localpilot.enter_cell import CellEnterTransaction
from localpilot.openclaw_gateway import OUTCOME_RE


class DownstreamPort(Protocol):
    def handle(self, name: str, arguments: dict[str, Any]) -> str: ...


def refusal(message: str) -> str:
    return f"outcome: not_started\n{message}"


def parse_outcome(reply: str) -> str:
    match = OUTCOME_RE.search(reply or "")
    if match:
        return match.group(1)
    return "unknown"


class CellDispatchGate:
    def __init__(self, downstream: DownstreamPort, target: dict[str, Any]) -> None:
        self.downstream = downstream
        self.machine = CellExecutionMachine(target)
        self.editor_owned = False

    def handle(self, name: str, arguments: dict[str, Any] | None = None) -> str:
        args = dict(arguments or {})
        if name == "enter_cell":
            transaction = CellEnterTransaction(
                self.downstream,
                self.machine.target,
                editor_owned=self.editor_owned,
            )
            reply = transaction.enter_cell(args)
            self.editor_owned = transaction.editor_owned
            return reply
        reason = self.machine.authorize(name, args)
        if reason:
            self.machine.needs_reconcile = True
            self.machine.latest_observation = ""
            return refusal(reason)
        reply = self.downstream.handle(name, args)
        if name == "observe":
            self.machine.record_observe(reply)
            return reply
        self.machine.record_act(args, parse_outcome(reply))
        return reply
