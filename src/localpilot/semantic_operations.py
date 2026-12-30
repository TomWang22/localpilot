"""Resolve semantic record operations onto observed rows and columns."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from localpilot.extract import HEADER_TO_FIELD, facts_by_field
from localpilot.header_observation import headers_are_complete

ALLOWED_OPERATIONS = {"skip", "insert", "update", "correct"}
ALLOWED_COLS = tuple(chr(ord("A") + index) for index in range(17))
IDENTITY_HEADERS = ("employee ID", "name")


@dataclass
class SemanticResolution:
    ok: bool
    operation: str = ""
    table_row: str = ""
    cells: list[dict[str, str]] = field(default_factory=list)
    reasons: list[str] = field(default_factory=list)


def semantic_plan_schema_text(*, source: str) -> str:
    return (
        "Return one JSON object with keys skill, source, operation, match, and fields. "
        "skill must be the string onboarding-register. "
        f"source must be the string {source}. "
        "operation must be skip, insert, update, or correct. "
        "match is an object of observed header names to identity values used to find an existing record. "
        "fields is an object of observed header names to values that this operation should write. "
        "Empty field values are omitted. Do not clear an occupied cell by sending an empty value. "
        "Use observed header names such as employee ID. "
        "Do not assign a spreadsheet row or column letter. "
        "Do not invent values. Do not wrap the object in another key."
    )


def _header_columns(headers: dict[str, str]) -> dict[str, str]:
    mapping: dict[str, str] = {}
    for column, header in (headers or {}).items():
        name = str(header or "").strip()
        if name:
            mapping[name] = str(column)
    return mapping


def _row_empty(row: dict[str, str]) -> bool:
    return not any(str(value or "").strip() for value in (row or {}).values())


def _identity_matches(
    rows: dict[str, dict[str, str]],
    headers: dict[str, str],
    match: dict[str, str],
) -> list[str]:
    columns = _header_columns(headers)
    hits: list[str] = []
    for row_id, row in rows.items():
        if str(row_id) == "1":
            continue
        matched = True
        used = False
        for header in IDENTITY_HEADERS:
            wanted = str(match.get(header) or "").strip()
            if not wanted:
                continue
            used = True
            column = columns.get(header)
            actual = str((row or {}).get(column or "", "") or "").strip()
            if actual != wanted:
                matched = False
                break
        if used and matched and not _row_empty(row):
            hits.append(str(row_id))
    return hits


def _first_empty_row(rows: dict[str, dict[str, str]]) -> str:
    for row_id in sorted(rows, key=lambda item: int(item) if str(item).isdigit() else 10**9):
        if str(row_id) == "1":
            continue
        if _row_empty(rows[row_id]):
            return str(row_id)
    return ""


def resolve_semantic_operation(
    payload: dict[str, Any],
    *,
    headers: dict[str, str],
    rows: dict[str, dict[str, str]],
    extraction: dict[str, Any],
    expected_source: str,
) -> SemanticResolution:
    reasons: list[str] = []
    if not isinstance(payload, dict):
        return SemanticResolution(ok=False, reasons=["Semantic operation must be a JSON object."])
    if payload.get("skill") != "onboarding-register":
        reasons.append("Semantic skill must be onboarding-register.")
    if str(payload.get("source") or "") != expected_source:
        reasons.append("Semantic source does not match the current source message.")
    if "table_row" in payload or "table_col" in payload or "cells" in payload:
        reasons.append("Physical row or column assignment is not accepted.")
    operation = str(payload.get("operation") or "")
    if operation not in ALLOWED_OPERATIONS:
        reasons.append("Semantic operation is not allowed.")
    if not headers_are_complete(headers):
        reasons.append("Observed headers must cover every spreadsheet column before processing.")
    columns = _header_columns(headers)
    match = payload.get("match") if isinstance(payload.get("match"), dict) else {}
    fields = payload.get("fields") if isinstance(payload.get("fields"), dict) else {}
    match = {str(key): str(value or "") for key, value in match.items()}
    fields = {
        str(key): str(value or "")
        for key, value in fields.items()
        if str(value or "").strip()
    }
    for header in list(match) + list(fields):
        if header not in columns:
            reasons.append(f"Header {header!r} was not independently observed.")
    facts = facts_by_field(extraction if isinstance(extraction, dict) else {})
    if operation == "insert":
        for header, field_name in HEADER_TO_FIELD.items():
            if header in fields or header not in columns:
                continue
            fact = facts.get(field_name) or {}
            if str(fact.get("status") or "") == "present" and str(fact.get("value") or ""):
                fields[header] = str(fact.get("value") or "")
    for header, value in fields.items():
        field_name = HEADER_TO_FIELD.get(header)
        fact = facts.get(field_name or "")
        if not fact:
            reasons.append(f"Field {header!r} has no extracted fact.")
            continue
        if str(fact.get("status") or "") != "present" or str(fact.get("value") or "") != value:
            reasons.append(f"Field {header!r} is not supported by the extracted source facts.")
    table_row = ""
    if operation == "skip":
        if fields:
            reasons.append("A skip operation cannot write fields.")
    elif operation == "insert":
        identity = {
            "employee ID": fields.get("employee ID") or match.get("employee ID") or "",
            "name": fields.get("name") or match.get("name") or "",
        }
        existing = _identity_matches(rows, headers, identity) if any(identity.values()) else []
        if len(existing) > 1:
            reasons.append("Insert identity is ambiguous.")
        elif existing:
            reasons.append("Insert identity already exists.")
        table_row = _first_empty_row(rows)
        if not table_row:
            reasons.append("No empty row is available for insert.")
    elif operation in {"update", "correct"}:
        hits = _identity_matches(rows, headers, match)
        if not any(str(match.get(header) or "").strip() for header in IDENTITY_HEADERS):
            reasons.append("Update or correct requires an employee identity.")
        elif len(hits) > 1:
            reasons.append("Record identity is ambiguous.")
        elif not hits:
            reasons.append("No existing record matches that identity.")
        else:
            table_row = hits[0]
    observed_row = dict(rows.get(table_row) or {column: "" for column in ALLOWED_COLS})
    cells: list[dict[str, str]] = []
    for column in ALLOWED_COLS:
        header = str(headers.get(column) or "")
        current = str(observed_row.get(column) or "")
        if header in fields:
            value = fields[header]
            action = "enter"
        elif current:
            value = current
            action = "preserve"
        else:
            value = ""
            action = "leave_blank"
        cells.append(
            {
                "table_col": column,
                "header": header,
                "value": value,
                "action": action,
            }
        )
    return SemanticResolution(
        ok=not reasons,
        operation=operation,
        table_row=table_row,
        cells=cells,
        reasons=reasons,
    )
