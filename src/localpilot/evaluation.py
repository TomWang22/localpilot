"""Independent evaluation loading and comparison. Not used in model prompts."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def load_evaluation(path: Path) -> dict[str, Any]:
    payload = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(payload, dict) or "row" not in payload or "headers" not in payload:
        raise ValueError("Evaluation file must contain headers and a row.")
    return payload


HEADER_TO_FIELD = {
    "name": "name",
    "employee ID": "employee_id",
    "job title": "job_title",
    "department": "department",
    "employment type": "employment_type",
    "start date": "start_date",
    "salary": "salary",
    "hourly rate": "hourly_rate",
    "compensation basis": "compensation_basis",
    "currency": "currency",
    "pay frequency": "pay_frequency",
    "bonus": "bonus",
    "manager": "manager",
    "location": "location",
    "onboarding status": "onboarding_status",
    "source email identifier": "source_email_identifier",
    "notes": "notes",
}


def score_extraction(extraction: dict[str, Any], evaluation: dict[str, Any]) -> dict[str, Any]:
    expected = evaluation.get("row") or {}
    headers = list(evaluation.get("headers") or expected.keys())
    facts = {
        str(item.get("field")): item
        for item in (extraction.get("facts") or [])
        if isinstance(item, dict)
    }
    mismatches: list[str] = []
    matched = 0
    for header in headers:
        field_name = HEADER_TO_FIELD.get(str(header), "")
        fact = facts.get(field_name) or {}
        actual = "" if fact.get("value") is None else str(fact.get("value"))
        right = "" if expected.get(header) is None else str(expected.get(header))
        status = str(fact.get("status") or "")
        blank_ok = right == "" and status in {"missing", "inapplicable"} and actual == ""
        present_ok = right != "" and status == "present" and actual == right
        if blank_ok or present_ok:
            matched += 1
        else:
            mismatches.append(str(header))
    schema_ok = (
        isinstance(extraction, dict)
        and extraction.get("skill") == "onboarding-register"
        and isinstance(extraction.get("facts"), list)
        and len(extraction.get("facts") or []) == 17
    )
    return {
        "schema_ok": schema_ok,
        "accurate": matched == len(headers) and bool(headers),
        "matched": matched,
        "total": len(headers),
        "mismatches": mismatches,
    }


def score_extraction_values(extraction: dict[str, Any], evaluation: dict[str, Any]) -> dict[str, Any]:
    expected = evaluation.get("row") or {}
    headers = list(evaluation.get("headers") or expected.keys())
    facts = {
        str(item.get("field")): item
        for item in (extraction.get("facts") or [])
        if isinstance(item, dict)
    }
    mismatches: list[str] = []
    matched = 0
    for header in headers:
        field_name = HEADER_TO_FIELD.get(str(header), "")
        fact = facts.get(field_name) or {}
        actual = "" if fact.get("value") is None else str(fact.get("value"))
        right = "" if expected.get(header) is None else str(expected.get(header))
        if actual == right:
            matched += 1
        else:
            mismatches.append(str(header))
    return {
        "matched": matched,
        "total": len(headers),
        "mismatches": mismatches,
        "accurate": matched == len(headers) and bool(headers),
    }


def score_plan(plan: dict[str, Any], evaluation: dict[str, Any]) -> dict[str, Any]:
    expected = evaluation.get("row") or {}
    headers = list(evaluation.get("headers") or expected.keys())
    cells = {
        str(item.get("header")): item
        for item in (plan.get("cells") or [])
        if isinstance(item, dict)
    }
    mismatches: list[str] = []
    matched = 0
    for header in headers:
        cell = cells.get(str(header)) or {}
        actual = "" if cell.get("value") is None else str(cell.get("value"))
        right = "" if expected.get(header) is None else str(expected.get(header))
        if actual == right:
            matched += 1
        else:
            mismatches.append(str(header))
    schema_ok = (
        isinstance(plan, dict)
        and plan.get("skill") == "onboarding-register"
        and str(plan.get("table_row") or "") == "3"
        and isinstance(plan.get("cells"), list)
        and len(plan.get("cells") or []) == 17
    )
    return {
        "schema_ok": schema_ok,
        "accurate": matched == len(headers) and bool(headers),
        "matched": matched,
        "total": len(headers),
        "mismatches": mismatches,
    }


def compare_row(actual: dict[str, str], evaluation: dict[str, Any]) -> list[str]:
    failures: list[str] = []
    expected = evaluation.get("row") or {}
    headers = list(evaluation.get("headers") or expected.keys())
    for header in headers:
        left = "" if actual.get(header) is None else str(actual.get(header))
        right = "" if expected.get(header) is None else str(expected.get(header))
        if left != right:
            failures.append(f"{header}: {left!r} != {right!r}")
    return failures
