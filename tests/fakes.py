"""Mock OpenClaw, desktop, lease, approval, and clock ports for Phase 1 tests."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class FakeTurn:
    visible_text: str
    stop_reason: str = "stop"
    tool_calls: list[dict[str, Any]] = field(default_factory=list)
    output_tokens: int = 0
    openclaw_status: str = "ok"


class FakeOpenClaw:
    def __init__(self, turns: list[FakeTurn]) -> None:
        self._turns = list(turns)
        self.prompts: list[str] = []

    def run_turn(self, prompt: str) -> FakeTurn:
        self.prompts.append(prompt)
        if not self._turns:
            raise AssertionError("FakeOpenClaw received an unexpected extra turn")
        return self._turns.pop(0)


class FakeDesktop:
    def __init__(self, observations: dict[str, dict[str, Any]]) -> None:
        self.observations = observations
        self.observe_calls: list[str] = []

    def observe(self, source: str) -> dict[str, Any]:
        self.observe_calls.append(source)
        if source not in self.observations:
            raise KeyError(source)
        return dict(self.observations[source])


class FakeLease:
    def __init__(self, active: bool = True) -> None:
        self.active = active

    def is_active(self) -> bool:
        return self.active


class FakeApproval:
    def __init__(self, granted: bool = False) -> None:
        self.granted = granted

    def is_granted(self, task_id: str) -> bool:
        return self.granted


class FakeClock:
    def __init__(self, now: float = 1_000.0) -> None:
        self.now = now

    def time(self) -> float:
        return self.now
