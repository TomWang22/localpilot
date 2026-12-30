"""Structured complete-row plan validation. This does not hold evaluation answers."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from typing import Any

ALLOWED_ACTIONS = {"preserve", "enter", "leave_blank"}
ALLOWED_OPERATIONS = {"skip", "insert", "update", "correct"}
ALLOWED_COLS = tuple(chr(ord("A") + index) for index in range(17))
CONTROL_RE = re.compile(r"[\x00-\x1f\x7f]")
FENCE_RE = re.compile(r"```(?:json)?\s*(\{.*?\})\s*```", re.DOTALL)


@dataclass
class PlanValidation:
    ok: bool
    plan: dict[str, Any] = field(default_factory=dict)
    reasons: list[str] = field(default_factory=list)


@dataclass
class PlanCanonicalization:
    ok: bool
    plan: dict[str, Any] = field(default_factory=dict)
    raw_plan: dict[str, Any] = field(default_factory=dict)
    normalizations: list[dict[str, Any]] = field(default_factory=list)
    reasons: list[str] = field(default_factory=list)


def plan_schema_text() -> str:
    return (
        "Return one JSON object with keys skill, source, window, table_row, and cells. "
        "skill must be the string onboarding-register. "
        "source must be the string teaching/TEACH-002.txt. "
        "window must be the string New-Hire-Onboarding-Register-WORKING. "
        "table_row must be the string 3. "
        "cells must be an array of 17 objects in column order A through Q. "
        "Each cell object requires string keys table_col, header, value, and action. "
        "table_col must be A through Q in order. "
        "header must equal the independently observed header for that column. "
        "value must be a string. "
        "action must be preserve, enter, or leave_blank. "
        "Column A must use action preserve and the independently observed name. "
        "A blank cell must use action leave_blank and value \"\". "
        "An entered cell must use action enter and a non-empty string value. "
        "Do not wrap the object in another key."
    )


def extract_plan(text: str) -> dict[str, Any]:
    stripped = (text or "").strip()
    if not stripped:
        raise ValueError("No plan text was provided.")
    candidates = [stripped]
    fenced = FENCE_RE.search(stripped)
    if fenced:
        candidates.insert(0, fenced.group(1))
    start = stripped.find("{")
    end = stripped.rfind("}")
    if start >= 0 and end > start:
        candidates.append(stripped[start : end + 1])
    last_error = "Plan text did not contain a JSON object."
    for candidate in candidates:
        try:
            payload = json.loads(candidate)
        except json.JSONDecodeError as exc:
            last_error = str(exc)
            continue
        if isinstance(payload, dict):
            return payload
    raise ValueError(last_error)


def _copy_plan(payload: dict[str, Any]) -> dict[str, Any]:
    cells = []
    for item in payload.get("cells") or []:
        cells.append(dict(item) if isinstance(item, dict) else item)
    copied = dict(payload)
    copied["cells"] = cells
    return copied


def canonicalize_plan(
    payload: dict[str, Any],
    *,
    observed_headers: list[str],
) -> PlanCanonicalization:
    raw = _copy_plan(payload if isinstance(payload, dict) else {})
    reasons: list[str] = []
    if not isinstance(payload, dict):
        return PlanCanonicalization(ok=False, raw_plan=raw, reasons=["Plan must be a JSON object."])
    cells = payload.get("cells")
    if not isinstance(cells, list) or len(cells) != 17:
        reasons.append("Plan must contain 17 cells.")
        return PlanCanonicalization(ok=False, raw_plan=raw, reasons=reasons)
    if len(observed_headers) != 17:
        reasons.append("Observed headers must cover 17 columns.")
    canonical_cells: list[dict[str, Any]] = []
    normalizations: list[dict[str, Any]] = []
    seen: set[str] = set()
    for index, cell in enumerate(cells):
        expected_col = ALLOWED_COLS[index]
        expected_header = observed_headers[index] if index < len(observed_headers) else ""
        if not isinstance(cell, dict):
            reasons.append(f"Cell {expected_col} is not an object.")
            continue
        current = dict(cell)
        col = str(cell.get("table_col") or "")
        header = str(cell.get("header") or "")
        if col != expected_col or col in seen:
            reasons.append(f"Cell column {col!r} is not the allowed column {expected_col}.")
        seen.add(col)
        if header == expected_header:
            current["header"] = expected_header
        elif header == f"{col} {expected_header}" and col == expected_col:
            current["header"] = expected_header
            normalizations.append(
                {
                    "table_col": col,
                    "from_header": header,
                    "to_header": expected_header,
                    "reason": "column_letter_prefix",
                }
            )
        else:
            prefix = header.split(" ", 1)[0] if " " in header else ""
            if prefix and prefix != col:
                reasons.append(f"Cell {expected_col} header prefix does not match table_col.")
            elif header.startswith(f"{col} ") and header != f"{col} {expected_header}":
                reasons.append(f"Cell {expected_col} header is ambiguous or does not match the observed header.")
            else:
                reasons.append(f"Cell {expected_col} header does not match the observed header.")
        canonical_cells.append(current)
    if len(seen) != 17:
        reasons.append("Plan columns are duplicated or missing.")
    canonical = _copy_plan(payload)
    canonical["cells"] = canonical_cells
    return PlanCanonicalization(
        ok=not reasons,
        plan=canonical,
        raw_plan=raw,
        normalizations=normalizations,
        reasons=reasons,
    )


def _literal_value(value: Any) -> str | None:
    if not isinstance(value, str):
        return None
    if CONTROL_RE.search(value):
        return None
    if value.lstrip().startswith("="):
        return None
    return value


def validate_plan(
    payload: dict[str, Any],
    *,
    observed_headers: list[str],
    preserved_name: str,
) -> PlanValidation:
    reasons: list[str] = []
    if not isinstance(payload, dict):
        return PlanValidation(ok=False, reasons=["Plan must be a JSON object."])
    if payload.get("skill") != "onboarding-register":
        reasons.append("Plan skill must be onboarding-register.")
    if str(payload.get("table_row") or "") != "3":
        reasons.append("Plan table_row must be 3.")
    cells = payload.get("cells")
    if not isinstance(cells, list) or len(cells) != 17:
        reasons.append("Plan must contain 17 cells.")
        return PlanValidation(ok=False, plan=dict(payload), reasons=reasons)
    if len(observed_headers) != 17:
        reasons.append("Observed headers must cover 17 columns.")
    seen: set[str] = set()
    for index, cell in enumerate(cells):
        expected_col = ALLOWED_COLS[index]
        expected_header = observed_headers[index] if index < len(observed_headers) else ""
        if not isinstance(cell, dict):
            reasons.append(f"Cell {expected_col} is not an object.")
            continue
        col = str(cell.get("table_col") or "")
        header = str(cell.get("header") or "")
        action = str(cell.get("action") or "")
        value = cell.get("value")
        if col != expected_col or col in seen:
            reasons.append(f"Cell column {col!r} is not the allowed column {expected_col}.")
        seen.add(col)
        if header != expected_header:
            reasons.append(f"Cell {expected_col} header does not match the observed header.")
        if action not in ALLOWED_ACTIONS:
            reasons.append(f"Cell {expected_col} action is not allowed.")
        literal = _literal_value(value)
        if literal is None:
            reasons.append(f"Cell {expected_col} value is not a permitted literal.")
            continue
        if expected_col == "A":
            if action != "preserve" or literal != preserved_name:
                reasons.append("Cell A must preserve the independently observed name.")
        elif action == "preserve":
            reasons.append(f"Cell {expected_col} cannot use preserve.")
        elif action == "leave_blank" and literal != "":
            reasons.append(f"Cell {expected_col} leave_blank requires an empty value.")
        elif action == "enter" and literal == "":
            reasons.append(f"Cell {expected_col} enter requires a literal value.")
    return PlanValidation(ok=not reasons, plan=dict(payload), reasons=reasons)


def record_plan_schema_text(*, source: str, window: str) -> str:
    return (
        "Return one JSON object with keys skill, source, window, table_row, operation, and cells. "
        "skill must be the string onboarding-register. "
        f"source must be the string {source}. "
        f"window must be the current bound window title {window}. "
        "table_row must be the spreadsheet row chosen from the observed workbook. "
        "operation must be skip, insert, update, or correct. "
        "cells must be an array of 17 objects in column order A through Q. "
        "Each cell object requires string keys table_col, header, value, and action. "
        "table_col must be A through Q in order. "
        "header must equal the independently observed header for that column. "
        "value must be a string. "
        "action must be preserve, enter, or leave_blank. "
        "preserve must repeat the independently observed cell value. "
        "leave_blank requires value \"\" and may be used only for an empty observed cell. "
        "enter requires a non-empty value supported by the extracted source facts. "
        "Do not invent values. Do not wrap the object in another key."
    )


def validate_record_plan(
    payload: dict[str, Any],
    *,
    observed_headers: list[str],
    observed_row: dict[str, str],
    expected_source: str,
    expected_window: str,
    header_row: str = "1",
) -> PlanValidation:
    reasons: list[str] = []
    if not isinstance(payload, dict):
        return PlanValidation(ok=False, reasons=["Plan must be a JSON object."])
    if payload.get("skill") != "onboarding-register":
        reasons.append("Plan skill must be onboarding-register.")
    if str(payload.get("source") or "") != expected_source:
        reasons.append("Plan source does not match the current source message.")
    if str(payload.get("window") or "") != expected_window:
        reasons.append("Plan window does not match the bound document.")
    table_row = str(payload.get("table_row") or "")
    if not table_row.isdigit() or table_row == str(header_row):
        reasons.append("Plan table_row must be a data row chosen from the observed workbook.")
    operation = str(payload.get("operation") or "")
    if operation not in ALLOWED_OPERATIONS:
        reasons.append("Plan operation is not allowed.")
    cells = payload.get("cells")
    if not isinstance(cells, list) or len(cells) != 17:
        reasons.append("Plan must contain 17 cells.")
        return PlanValidation(ok=False, plan=dict(payload), reasons=reasons)
    if len(observed_headers) != 17:
        reasons.append("Observed headers must cover 17 columns.")
    observed = {str(key): str(value or "") for key, value in (observed_row or {}).items()}
    occupied = any(observed.get(col) for col in ALLOWED_COLS)
    if operation == "insert" and occupied:
        reasons.append("Insert requires an empty observed row.")
    if operation in {"update", "correct"} and not occupied:
        reasons.append("Update or correct requires an occupied observed row.")
    seen: set[str] = set()
    for index, cell in enumerate(cells):
        expected_col = ALLOWED_COLS[index]
        expected_header = observed_headers[index] if index < len(observed_headers) else ""
        if not isinstance(cell, dict):
            reasons.append(f"Cell {expected_col} is not an object.")
            continue
        col = str(cell.get("table_col") or "")
        header = str(cell.get("header") or "")
        action = str(cell.get("action") or "")
        value = cell.get("value")
        if col != expected_col or col in seen:
            reasons.append(f"Cell column {col!r} is not the allowed column {expected_col}.")
        seen.add(col)
        if header != expected_header:
            reasons.append(f"Cell {expected_col} header does not match the observed header.")
        if action not in ALLOWED_ACTIONS:
            reasons.append(f"Cell {expected_col} action is not allowed.")
        literal = _literal_value(value)
        if literal is None:
            reasons.append(f"Cell {expected_col} value is not a permitted literal.")
            continue
        current = observed.get(expected_col, "")
        if action == "preserve" and literal != current:
            reasons.append(f"Cell {expected_col} preserve value does not match the observed cell.")
        elif action == "leave_blank" and literal != "":
            reasons.append(f"Cell {expected_col} leave_blank requires an empty value.")
        elif action == "leave_blank" and current:
            reasons.append(f"Cell {expected_col} cannot leave blank an occupied cell.")
        elif action == "enter" and literal == "":
            reasons.append(f"Cell {expected_col} enter requires a literal value.")
        if operation == "skip" and action == "enter":
            reasons.append("A skip plan cannot enter cell values.")
    return PlanValidation(ok=not reasons, plan=dict(payload), reasons=reasons)
