"""Stage A source-fact extraction schema. This does not hold evaluation answers."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any

FACT_FIELDS = (
    "name",
    "employee_id",
    "job_title",
    "department",
    "employment_type",
    "start_date",
    "salary",
    "hourly_rate",
    "compensation_basis",
    "currency",
    "pay_frequency",
    "bonus",
    "manager",
    "location",
    "onboarding_status",
    "source_email_identifier",
    "notes",
)
MODEL_FACT_FIELDS = tuple(
    field_name for field_name in FACT_FIELDS if field_name != "source_email_identifier"
)
SUPPORTED_COMPENSATION_CATEGORIES = ("hourly", "salary")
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
ALLOWED_STATUSES = {"present", "missing", "inapplicable"}
FENCE_RE = re.compile(r"```(?:json)?\s*(\{.*?\})\s*```", re.DOTALL)
WHITESPACE_RE = re.compile(r"\s+")
IDENTITY_RE = re.compile(r"(?im)^Identifier:\s*(\S+)\s*$")
EXTRACTION_PROMPT = (
    "Retrieve the saved onboarding-register skill with skills_read. "
    "Read teaching/TEACH-002.txt. Extract every relevant source fact into the "
    "required JSON schema. Distinguish present, missing, and inapplicable fields. "
    "Include source evidence quoted from the teaching message for each extracted "
    "fact. Do not invent values. Do not read any evaluation file."
)
COMPENSATION_GUIDANCE = (
    "For compensation_basis, distinguish hourly compensation, annual salary, "
    "and any other compensation form explicitly supported by the source. "
    "If the source states pay per hour, the basis is hourly. "
    "If the source states an annual salary, the basis is salary. "
    "If no compensation form is stated, mark compensation_basis missing. "
    "If one form is stated, mark the other compensation amount inapplicable. "
    "Do not invent a compensation form."
)
LINE_REF_RE = re.compile(
    r"^(?:L|lines?\s+)(\d+)(?:\s*[-:]\s*(?:L|lines?\s+)?(\d+))?(?:\s*:\s*(.*))?$",
    re.IGNORECASE,
)
IDENTIFIER_PROVENANCE = {
    "owner": "controller",
    "source": "ingestion_metadata",
    "origin": "message_identity",
}
TEACHING_SOURCE = "teaching/TEACH-002.txt"
DATE_TOKEN_RE = re.compile(
    r"\b(?:\d{4}-\d{2}-\d{2}|\d{1,2} [A-Za-z]{3,9} \d{4}|[A-Za-z]{3,9} \d{1,2},? \d{4})\b"
)
DATE_FORMATS = (
    "%Y-%m-%d",
    "%d %b %Y",
    "%d %B %Y",
    "%b %d %Y",
    "%B %d %Y",
    "%b %d, %Y",
    "%B %d, %Y",
    "%d %b %y",
    "%d %B %y",
)
NON_NUMERIC_RE = re.compile(r"[^0-9.]")


@dataclass
class ExtractionValidation:
    ok: bool
    extraction: dict[str, Any] = field(default_factory=dict)
    reasons: list[str] = field(default_factory=list)


@dataclass
class AssemblyResult:
    ok: bool
    extraction: dict[str, Any] = field(default_factory=dict)
    raw_extraction: dict[str, Any] = field(default_factory=dict)
    transformations: list[dict[str, Any]] = field(default_factory=list)
    reasons: list[str] = field(default_factory=list)


def extraction_schema_text(*, source: str = TEACHING_SOURCE) -> str:
    fields = ", ".join(MODEL_FACT_FIELDS)
    return (
        "Return one JSON object with keys skill, source, and facts. "
        "skill must be the string onboarding-register. "
        f"source must be the string {source}. "
        "facts must be an array of 16 objects, one for each field: "
        f"{fields}. "
        "Each fact object requires string keys field, status, value, and evidence. "
        "status must be present, missing, or inapplicable. "
        "A present fact requires a non-empty string value and source evidence. "
        "Evidence may be a source line reference such as L3, a span such as L3-L4, "
        "a numbered-line citation such as L3: <that line's text>, or a quote from that source. "
        "A missing or inapplicable fact requires an empty string value. "
        "Evidence matching ignores only whitespace differences. "
        "Do not wrap the object in another key. "
        f"{COMPENSATION_GUIDANCE}"
    )


def normalize_whitespace(text: str) -> str:
    return WHITESPACE_RE.sub(" ", text or "").strip()


def numbered_source_text(source_text: str) -> str:
    lines = (source_text or "").splitlines()
    return "\n".join(f"L{index}: {line}" for index, line in enumerate(lines, start=1))


def is_evidence_reference(evidence: str) -> bool:
    return bool(LINE_REF_RE.fullmatch((evidence or "").strip()))


def resolve_evidence_reference(evidence: str, source_text: str) -> str:
    match = LINE_REF_RE.fullmatch((evidence or "").strip())
    if not match:
        return ""
    start = int(match.group(1))
    end = int(match.group(2) or start)
    copied = match.group(3)
    lines = (source_text or "").splitlines()
    if start < 1 or end < start or end > len(lines):
        return ""
    resolved = "\n".join(lines[start - 1 : end])
    if copied is not None and copied.strip():
        needle = normalize_whitespace(copied)
        if needle not in normalize_whitespace(resolved):
            if match.group(2) is not None:
                return ""
            expanded = ""
            for span_end in range(start, len(lines) + 1):
                candidate = "\n".join(lines[start - 1 : span_end])
                if needle in normalize_whitespace(candidate):
                    expanded = candidate
                    break
            if not expanded:
                return ""
            resolved = expanded
    return resolved


def resolved_evidence_text(evidence: str, source_text: str) -> str:
    resolved = resolve_evidence_reference(evidence, source_text)
    return resolved if resolved else (evidence or "")


def evidence_in_source(evidence: str, source_text: str) -> bool:
    if is_evidence_reference(evidence):
        return bool(resolve_evidence_reference(evidence, source_text))
    needle = normalize_whitespace(evidence)
    haystack = normalize_whitespace(source_text)
    return bool(needle) and needle in haystack


def message_identity_from_source(source_text: str) -> str:
    match = IDENTITY_RE.search(source_text or "")
    return match.group(1) if match else ""


def extract_extraction(text: str) -> dict[str, Any]:
    stripped = (text or "").strip()
    if not stripped:
        raise ValueError("No extraction text was provided.")
    candidates = [stripped]
    fenced = FENCE_RE.search(stripped)
    if fenced:
        candidates.insert(0, fenced.group(1))
    start = stripped.find("{")
    end = stripped.rfind("}")
    if start >= 0 and end > start:
        candidates.append(stripped[start : end + 1])
    last_error = "Extraction text did not contain a JSON object."
    for candidate in candidates:
        try:
            payload = json.loads(candidate)
        except json.JSONDecodeError as exc:
            last_error = str(exc)
            continue
        if isinstance(payload, dict):
            return payload
    raise ValueError(last_error)


def compensation_evidence_supports(category: str, evidence: str) -> bool:
    text = normalize_whitespace(evidence).lower()
    if category == "hourly":
        return (
            "per hour" in text
            or "hourly" in text
            or "/hour" in text
            or "/hr" in text
        )
    if category == "salary":
        return "salary" in text or "per year" in text or "annual" in text
    return False


def parse_date_value(text: str):
    cleaned = normalize_whitespace(text).replace(",", "")
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(cleaned, fmt).date()
        except ValueError:
            continue
    return None


def dates_in_text(text: str) -> list:
    found = []
    for match in DATE_TOKEN_RE.finditer(text or ""):
        parsed = parse_date_value(match.group(0))
        if parsed is not None:
            found.append(parsed)
    parsed_whole = parse_date_value(text or "")
    if parsed_whole is not None:
        found.append(parsed_whole)
    return found


def numeric_core(text: str) -> str:
    return NON_NUMERIC_RE.sub("", (text or "").replace(",", ""))


def value_supported_by_source(
    field_name: str,
    value: str,
    evidence: str,
    source_text: str,
) -> bool:
    needle = normalize_whitespace(value)
    referenced = is_evidence_reference(evidence)
    support_text = resolved_evidence_text(evidence, source_text) if referenced else source_text
    haystack = normalize_whitespace(support_text)
    if needle and needle.lower() in haystack.lower():
        return True
    if field_name == "compensation_basis":
        category = needle.lower()
        return category in SUPPORTED_COMPENSATION_CATEGORIES and compensation_evidence_supports(
            category, resolved_evidence_text(evidence, source_text) or support_text
        )
    if field_name == "start_date":
        parsed = parse_date_value(value)
        if parsed is not None and parsed in dates_in_text(resolved_evidence_text(evidence, source_text)) + dates_in_text(
            support_text
        ):
            return True
    digits = numeric_core(value)
    if digits and digits in numeric_core(support_text):
        return True
    return False


def _copy_payload(payload: dict[str, Any]) -> dict[str, Any]:
    facts = []
    for item in payload.get("facts") or []:
        facts.append(dict(item) if isinstance(item, dict) else item)
    copied = dict(payload)
    copied["facts"] = facts
    return copied


def _model_facts(payload: dict[str, Any]) -> tuple[list[dict[str, Any]], list[str]]:
    reasons: list[str] = []
    facts = payload.get("facts")
    if not isinstance(facts, list):
        return [], ["Extraction facts are required."]
    by_field: dict[str, dict[str, Any]] = {}
    for item in facts:
        if not isinstance(item, dict):
            reasons.append("A fact is not an object.")
            continue
        field_name = str(item.get("field") or "")
        if field_name in by_field:
            reasons.append(f"Fact field {field_name!r} is duplicated.")
            continue
        by_field[field_name] = dict(item)
    missing = [field_name for field_name in MODEL_FACT_FIELDS if field_name not in by_field]
    extra = [
        field_name
        for field_name in by_field
        if field_name not in MODEL_FACT_FIELDS and field_name != "source_email_identifier"
    ]
    if missing:
        reasons.append("Model extraction is missing required fields.")
    if extra:
        reasons.append("Model extraction contains unexpected fields.")
    ordered_names = [str(item.get("field") or "") for item in facts if isinstance(item, dict)]
    expected_sixteen = list(MODEL_FACT_FIELDS)
    expected_seventeen = list(FACT_FIELDS)
    if ordered_names not in (expected_sixteen, expected_seventeen):
        reasons.append("Model extraction fields are not in the required order.")
    return [by_field[field_name] for field_name in MODEL_FACT_FIELDS if field_name in by_field], reasons


def normalize_compensation_fact(
    fact: dict[str, Any],
) -> tuple[dict[str, Any], dict[str, Any] | None, list[str]]:
    normalized = dict(fact)
    status = str(fact.get("status") or "")
    value = str(fact.get("value") or "")
    evidence = str(fact.get("evidence") or "")
    if status in ALLOWED_STATUSES:
        return normalized, None, []
    if status not in SUPPORTED_COMPENSATION_CATEGORIES:
        return normalized, None, ["Fact compensation_basis status is not allowed."]
    if value != status:
        return normalized, None, [
            "Fact compensation_basis status and value are contradictory or unsupported."
        ]
    if not compensation_evidence_supports(status, evidence):
        return normalized, None, [
            "Fact compensation_basis evidence does not support the stated category."
        ]
    normalized["status"] = "present"
    transformation = {
        "field": "compensation_basis",
        "from_status": status,
        "to_status": "present",
        "value": value,
        "reason": "supported_category_misplaced_in_status",
    }
    return normalized, transformation, []


def assemble_extraction(
    payload: dict[str, Any],
    *,
    source_text: str,
    message_identity: str,
    expected_source: str = TEACHING_SOURCE,
    require_value_grounding: bool = False,
) -> AssemblyResult:
    raw = _copy_payload(payload if isinstance(payload, dict) else {})
    reasons: list[str] = []
    if not isinstance(payload, dict):
        return AssemblyResult(ok=False, raw_extraction=raw, reasons=["Extraction must be a JSON object."])
    if not message_identity:
        reasons.append("Trusted ingestion metadata identity is required.")
    model_facts, model_reasons = _model_facts(payload)
    reasons.extend(model_reasons)
    transformations: list[dict[str, Any]] = []
    assembled_facts: list[dict[str, Any]] = []
    for fact in model_facts:
        current = dict(fact)
        if current.get("field") == "compensation_basis":
            current, transformation, compensation_reasons = normalize_compensation_fact(current)
            reasons.extend(compensation_reasons)
            if transformation:
                transformations.append(transformation)
        assembled_facts.append(current)
    if message_identity:
        assembled_facts.insert(
            FACT_FIELDS.index("source_email_identifier"),
            {
                "field": "source_email_identifier",
                "status": "present",
                "value": message_identity,
                "evidence": "",
                "provenance": dict(IDENTIFIER_PROVENANCE),
            },
        )
    assembled = {
        "skill": payload.get("skill"),
        "source": payload.get("source"),
        "facts": assembled_facts,
    }
    if reasons:
        return AssemblyResult(
            ok=False,
            extraction=assembled,
            raw_extraction=raw,
            transformations=transformations,
            reasons=reasons,
        )
    validated = validate_extraction(
        assembled,
        source_text=source_text,
        message_identity=message_identity,
        expected_source=expected_source,
        require_value_grounding=require_value_grounding,
    )
    return AssemblyResult(
        ok=validated.ok,
        extraction=validated.extraction,
        raw_extraction=raw,
        transformations=transformations,
        reasons=list(validated.reasons),
    )


def validate_extraction(
    payload: dict[str, Any],
    *,
    source_text: str,
    message_identity: str = "",
    expected_source: str = TEACHING_SOURCE,
    require_value_grounding: bool = False,
) -> ExtractionValidation:
    reasons: list[str] = []
    if not isinstance(payload, dict):
        return ExtractionValidation(ok=False, reasons=["Extraction must be a JSON object."])
    if payload.get("skill") != "onboarding-register":
        reasons.append("Extraction skill must be onboarding-register.")
    if payload.get("source") != expected_source:
        reasons.append(f"Extraction source must be {expected_source}.")
    facts = payload.get("facts")
    if not isinstance(facts, list) or len(facts) != len(FACT_FIELDS):
        reasons.append("Extraction must contain 17 facts.")
        return ExtractionValidation(ok=False, extraction=dict(payload), reasons=reasons)
    seen: set[str] = set()
    source = source_text or ""
    for index, fact in enumerate(facts):
        expected = FACT_FIELDS[index]
        if not isinstance(fact, dict):
            reasons.append(f"Fact {expected} is not an object.")
            continue
        field_name = str(fact.get("field") or "")
        status = str(fact.get("status") or "")
        value = fact.get("value")
        evidence = fact.get("evidence")
        provenance = fact.get("provenance") if isinstance(fact.get("provenance"), dict) else {}
        controller_owned = (
            expected == "source_email_identifier"
            and provenance.get("owner") == "controller"
            and provenance.get("source") == "ingestion_metadata"
        )
        if field_name != expected or field_name in seen:
            reasons.append(f"Fact field {field_name!r} is not the required field {expected}.")
        seen.add(field_name)
        if status not in ALLOWED_STATUSES:
            reasons.append(f"Fact {expected} status is not allowed.")
        if not isinstance(value, str):
            reasons.append(f"Fact {expected} value is not a string.")
            continue
        if not isinstance(evidence, str):
            reasons.append(f"Fact {expected} evidence is not a string.")
            continue
        if expected == "source_email_identifier" and not controller_owned:
            reasons.append(
                "Fact source_email_identifier must be supplied by controller ingestion metadata."
            )
        if status == "present":
            if not value:
                reasons.append(f"Fact {expected} present requires a non-empty value.")
            if not controller_owned and (not evidence or not evidence_in_source(evidence, source)):
                reasons.append(f"Fact {expected} evidence was not found in the teaching message.")
            if (
                require_value_grounding
                and not controller_owned
                and value
                and not value_supported_by_source(expected, value, evidence, source)
            ):
                reasons.append(f"Fact {expected} value is not supported by the source message.")
            if (
                expected == "source_email_identifier"
                and message_identity
                and value != message_identity
            ):
                reasons.append(
                    "Fact source_email_identifier must use the trusted ingestion metadata identity."
                )
        elif status in {"missing", "inapplicable"}:
            if value != "":
                reasons.append(f"Fact {expected} {status} requires an empty value.")
            if evidence and not evidence_in_source(evidence, source):
                reasons.append(f"Fact {expected} evidence was not found in the teaching message.")
    return ExtractionValidation(ok=not reasons, extraction=dict(payload), reasons=reasons)


def grounding_report(payload: dict[str, Any], *, source_text: str, message_identity: str = "") -> dict[str, Any]:
    reasons: list[str] = []
    facts = payload.get("facts") if isinstance(payload, dict) else None
    if not isinstance(facts, list):
        return {"grounded": False, "reasons": ["Extraction facts are required for source grounding."]}
    for fact in facts:
        if not isinstance(fact, dict):
            reasons.append("A fact is not an object.")
            continue
        field_name = str(fact.get("field") or "")
        evidence = fact.get("evidence")
        provenance = fact.get("provenance") if isinstance(fact.get("provenance"), dict) else {}
        controller_owned = (
            field_name == "source_email_identifier"
            and provenance.get("owner") == "controller"
            and provenance.get("source") == "ingestion_metadata"
        )
        if (
            not controller_owned
            and isinstance(evidence, str)
            and evidence
            and not evidence_in_source(evidence, source_text)
        ):
            reasons.append(f"Fact {field_name} evidence was not found in the teaching message.")
        if field_name == "source_email_identifier" and not controller_owned:
            reasons.append(
                "Fact source_email_identifier must be supplied by controller ingestion metadata."
            )
        if (
            field_name == "source_email_identifier"
            and message_identity
            and str(fact.get("status") or "") == "present"
            and str(fact.get("value") or "") != message_identity
        ):
            reasons.append("Fact source_email_identifier must use the trusted ingestion metadata identity.")
    return {"grounded": not reasons, "reasons": reasons}


def facts_by_field(extraction: dict[str, Any]) -> dict[str, dict[str, Any]]:
    found: dict[str, dict[str, Any]] = {}
    for fact in extraction.get("facts") or []:
        if isinstance(fact, dict) and fact.get("field"):
            found[str(fact["field"])] = fact
    return found


def check_plan_consistency(plan: dict[str, Any], extraction: dict[str, Any]) -> list[str]:
    reasons: list[str] = []
    facts = facts_by_field(extraction)
    cells = plan.get("cells") if isinstance(plan, dict) else None
    if not isinstance(cells, list):
        return ["Plan cells are required for consistency checking."]
    for cell in cells:
        if not isinstance(cell, dict):
            reasons.append("A plan cell is not an object.")
            continue
        header = str(cell.get("header") or "")
        field_name = HEADER_TO_FIELD.get(header)
        if not field_name or field_name not in facts:
            reasons.append(f"Plan header {header!r} has no extracted fact.")
            continue
        fact = facts[field_name]
        status = str(fact.get("status") or "")
        expected = str(fact.get("value") or "")
        action = str(cell.get("action") or "")
        value = str(cell.get("value") or "")
        col = str(cell.get("table_col") or "")
        if col == "A":
            if action != "preserve" or value != expected:
                reasons.append("Preserved name is inconsistent with the extracted name.")
            continue
        if status == "present":
            if action != "enter" or value != expected:
                reasons.append(f"Cell {col} is inconsistent with extracted fact {field_name}.")
        elif status in {"missing", "inapplicable"}:
            if action != "leave_blank" or value != "":
                reasons.append(f"Cell {col} is inconsistent with extracted blank fact {field_name}.")
        else:
            reasons.append(f"Extracted fact {field_name} has no usable status.")
    return reasons


def check_record_plan_consistency(
    plan: dict[str, Any],
    extraction: dict[str, Any],
    *,
    observed_row: dict[str, str],
) -> list[str]:
    reasons: list[str] = []
    facts = facts_by_field(extraction)
    cells = plan.get("cells") if isinstance(plan, dict) else None
    if not isinstance(cells, list):
        return ["Plan cells are required for consistency checking."]
    operation = str(plan.get("operation") or "")
    observed = {str(key): str(value or "") for key, value in (observed_row or {}).items()}
    entered_fields: set[str] = set()
    for cell in cells:
        if not isinstance(cell, dict):
            reasons.append("A plan cell is not an object.")
            continue
        header = str(cell.get("header") or "")
        field_name = HEADER_TO_FIELD.get(header)
        col = str(cell.get("table_col") or "")
        action = str(cell.get("action") or "")
        value = str(cell.get("value") or "")
        current = observed.get(col, "")
        if action == "preserve":
            if value != current:
                reasons.append(f"Cell {col} preserve value does not match the observed cell.")
            continue
        if action == "leave_blank":
            if value != "":
                reasons.append(f"Cell {col} leave_blank requires an empty value.")
            if current:
                reasons.append(f"Cell {col} cannot leave blank an occupied cell.")
            continue
        if action != "enter":
            reasons.append(f"Cell {col} action is not allowed.")
            continue
        if not field_name or field_name not in facts:
            reasons.append(f"Plan header {header!r} has no extracted fact.")
            continue
        fact = facts[field_name]
        expected = str(fact.get("value") or "")
        status = str(fact.get("status") or "")
        if status != "present" or value != expected:
            reasons.append(f"Cell {col} value is not supported by extracted fact {field_name}.")
        else:
            entered_fields.add(field_name)
    if operation == "skip":
        if any(str(cell.get("action") or "") == "enter" for cell in cells if isinstance(cell, dict)):
            reasons.append("A skip plan cannot enter cell values.")
        return reasons
    if operation == "insert":
        for field_name, fact in facts.items():
            if str(fact.get("status") or "") == "present" and field_name not in entered_fields:
                reasons.append(f"Insert plan is missing extracted fact {field_name}.")
    return reasons
