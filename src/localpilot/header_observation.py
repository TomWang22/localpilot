"""Complete spreadsheet header observation, including columns that start offscreen."""

from __future__ import annotations


def headers_are_complete(headers: dict[str, str], *, expected_columns: int = 17) -> bool:
    observed = headers or {}
    for index in range(expected_columns):
        column = _column_letter(index)
        if not str(observed.get(column) or "").strip():
            return False
    return True


def complete_header_observation(
    observe,
    *,
    reveal_offscreen=None,
    expected_columns: int = 17,
    attempts: int = 3,
) -> dict[str, str]:
    merged: dict[str, str] = {}
    for attempt in range(max(1, attempts)):
        observed = observe() or {}
        merged = merge_header_observations(merged, observed)
        if headers_are_complete(merged, expected_columns=expected_columns):
            return merged
        if reveal_offscreen is None or attempt == attempts - 1:
            break
        reveal_offscreen()
    return merged


def merge_header_observations(*observations: dict[str, str]) -> dict[str, str]:
    merged: dict[str, str] = {}
    for observation in observations:
        for column, value in (observation or {}).items():
            text = str(value or "").strip()
            if not text:
                continue
            current = str(merged.get(column) or "").strip()
            if current and current != text:
                raise ValueError(f"Header observations disagree for column {column}.")
            merged[str(column)] = text
    return merged


def _column_letter(index: int) -> str:
    return chr(ord("A") + index)
