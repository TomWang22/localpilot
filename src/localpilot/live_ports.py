"""Live lease, approval, clock, and independent desktop observation ports."""

from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any, Callable

from localpilot.extract import message_identity_from_source

BIDI_MARKS = ("\u200e", "\u200f", "\u202a", "\u202b", "\u202c", "\u202d", "\u202e")


def normalize_display(value: Any) -> str:
    text = "" if value is None else str(value)
    for mark in BIDI_MARKS:
        text = text.replace(mark, "")
    return text.strip()


def normalize_document(text: str) -> str:
    if text.endswith("\n"):
        return text[:-1]
    return text


class FileTeachingSource:
    def __init__(self, path: Path) -> None:
        self.path = Path(path)

    def read_teaching(self) -> str:
        return self.path.read_text(encoding="utf-8")

    def message_identity(self) -> str:
        return message_identity_from_source(self.read_teaching())


class SystemClock:
    def time(self) -> float:
        return time.time()


class FileLease:
    def __init__(self, path: Path, *, owner: str = "main") -> None:
        self.path = Path(path)
        self.owner = owner

    def is_active(self) -> bool:
        try:
            payload = json.loads(self.path.read_text())
        except (OSError, ValueError):
            return False
        if payload.get("owner") != self.owner:
            return False
        try:
            expires = float(payload.get("expires", 0))
        except (TypeError, ValueError):
            return False
        return time.time() < expires


class FileApproval:
    def __init__(self, path: Path) -> None:
        self.path = Path(path)

    def is_granted(self, task_id: str) -> bool:
        try:
            payload = json.loads(self.path.read_text())
        except (OSError, ValueError):
            return False
        return bool(payload.get("granted")) and str(payload.get("task_id") or "") == task_id


class LiveDesktopObserver:
    def __init__(
        self,
        *,
        calculator_reader: Callable[[], dict[str, Any]],
        textedit_reader: Callable[[], str],
        disk_reader: Callable[[], str],
    ) -> None:
        self.calculator_reader = calculator_reader
        self.textedit_reader = textedit_reader
        self.disk_reader = disk_reader

    def observe(self, source: str) -> dict[str, Any]:
        if source == "calculator":
            payload = dict(self.calculator_reader())
            if payload.get("screenshot_fields_present"):
                raise RuntimeError("Calculator observation included screenshot fields.")
            display = payload.get("display")
            payload["display_normalized"] = normalize_display(display)
            payload["screenshot_fields_present"] = bool(
                payload.get("screenshot_fields_present")
            )
            return payload
        if source == "textedit":
            return {"text": normalize_document(self.textedit_reader())}
        if source == "disk":
            return {"text": normalize_document(self.disk_reader())}
        raise ValueError(f"Unsupported observation source: {source}")
