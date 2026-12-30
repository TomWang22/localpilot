"""Staged extract, plan, execute, and verify for one discovered source message."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Protocol

from localpilot.execution import cell_values_match
from localpilot.extract import (
    MODEL_FACT_FIELDS,
    assemble_extraction,
    check_record_plan_consistency,
    extract_extraction,
    extraction_schema_text,
    numbered_source_text,
)
from localpilot.header_observation import headers_are_complete
from localpilot.plan import extract_plan
from localpilot.semantic_operations import (
    resolve_semantic_operation,
    semantic_plan_schema_text,
)

MAX_STAGE_ATTEMPTS = 2
HEADER_ORDER = (
    "name",
    "employee ID",
    "job title",
    "department",
    "employment type",
    "start date",
    "salary",
    "hourly rate",
    "compensation basis",
    "currency",
    "pay frequency",
    "bonus",
    "manager",
    "location",
    "onboarding status",
    "source email identifier",
    "notes",
)


class ModelPort(Protocol):
    def complete(self, prompt: str, schema: dict[str, Any] | None = None) -> str: ...


class WorkbookPort(Protocol):
    binding: dict[str, str]

    def observe_headers(self) -> dict[str, str]: ...
    def observe_occupied_rows(self) -> dict[str, dict[str, str]]: ...
    def observe_rows(self) -> dict[str, dict[str, str]]: ...
    def observe_row(self, table_row: str) -> dict[str, str]: ...
    def enter_cell(
        self,
        table_row: str,
        table_col: str,
        value: str,
        *,
        allow_overwrite: bool = False,
    ) -> str: ...


@dataclass
class MessageResult:
    ok: bool
    identity: str
    operation: str = ""
    table_row: str = ""
    reasons: list[str] = field(default_factory=list)
    entered: list[dict[str, str]] = field(default_factory=list)
    extraction: dict[str, Any] = field(default_factory=dict)
    plan: dict[str, Any] = field(default_factory=dict)


def extraction_schema() -> dict[str, Any]:
    return {
        "type": "object",
        "properties": {
            "skill": {"type": "string"},
            "source": {"type": "string"},
            "facts": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "field": {"type": "string", "enum": list(MODEL_FACT_FIELDS)},
                        "status": {"type": "string", "enum": ["present", "missing", "inapplicable"]},
                        "value": {"type": "string"},
                        "evidence": {"type": "string"},
                    },
                    "required": ["field", "status", "value", "evidence"],
                },
            },
        },
        "required": ["skill", "source", "facts"],
    }


def plan_schema() -> dict[str, Any]:
    return {
        "type": "object",
        "properties": {
            "skill": {"type": "string"},
            "source": {"type": "string"},
            "operation": {"type": "string", "enum": ["skip", "insert", "update", "correct"]},
            "match": {"type": "object", "additionalProperties": {"type": "string"}},
            "fields": {"type": "object", "additionalProperties": {"type": "string"}},
        },
        "required": ["skill", "source", "operation"],
    }


def extraction_prompt(*, skill_text: str, source_name: str, source_text: str) -> str:
    return (
        "Extract facts from this one source message only. "
        "Use the learned skill. Do not invent values. "
        "Cite evidence with a source line or span reference such as L3 or L3-L4. "
        "The numbered-line form L3: <that line's text> is also accepted. "
        "Cite only the line or span that actually contains the fact. "
        "A verbatim quote from the source is also accepted. "
        "Do not invent line numbers. "
        "If the message has no employee record, mark employee fields missing.\n\n"
        f"Learned skill:\n{skill_text}\n\n"
        f"Source file: {source_name}\n"
        f"Source message:\n{source_text}\n"
        f"Numbered source lines:\n{numbered_source_text(source_text)}\n\n"
        f"{extraction_schema_text(source=source_name)}"
    )


def plan_prompt(
    *,
    skill_text: str,
    source_name: str,
    extraction: dict[str, Any],
    headers: dict[str, str],
    occupied_rows: dict[str, dict[str, str]],
    window: str,
) -> str:
    return (
        "Determine the record change for this one source message from the extracted facts, "
        "the learned skill, and the independently observed workbook. "
        "Choose skip, insert, update, or correct. "
        "Identify existing records by observed header names such as employee ID or name. "
        "Do not assign a spreadsheet row or column letter. "
        "Do not invent values. Preserve completed records that this message does not change.\n\n"
        f"Learned skill:\n{skill_text}\n\n"
        f"Source file: {source_name}\n"
        f"Extracted facts:\n{json.dumps(extraction, indent=2, sort_keys=True)}\n\n"
        f"Observed window: {window}\n"
        f"Observed headers:\n{json.dumps(headers, indent=2, sort_keys=True)}\n\n"
        f"Observed rows:\n{json.dumps(occupied_rows, indent=2, sort_keys=True)}\n\n"
        f"{semantic_plan_schema_text(source=source_name)}"
    )


class MessagePipeline:
    def __init__(
        self,
        *,
        model: ModelPort,
        workbook: WorkbookPort,
        skill_text: str,
        checkpoint_dir: Path,
    ) -> None:
        self.model = model
        self.workbook = workbook
        self.skill_text = skill_text
        self.checkpoint_dir = Path(checkpoint_dir)
        self.checkpoint_dir.mkdir(parents=True, exist_ok=True)

    def process_message(
        self,
        *,
        identity: str,
        source_name: str,
        source_text: str,
    ) -> MessageResult:
        extraction = self._extract(identity=identity, source_name=source_name, source_text=source_text)
        if not extraction[0]:
            result = MessageResult(ok=False, identity=identity, reasons=extraction[1])
            self._write_checkpoint(result)
            return result
        assembled = extraction[2]
        headers = self.workbook.observe_headers()
        if not headers_are_complete(headers):
            result = MessageResult(
                ok=False,
                identity=identity,
                reasons=["Observed headers must cover every spreadsheet column before processing."],
                extraction=assembled,
            )
            self._write_checkpoint(result)
            return result
        observed_rows = self.workbook.observe_rows()
        window = str((self.workbook.binding or {}).get("title") or "")
        planned = self._plan(
            source_name=source_name,
            extraction=assembled,
            headers=headers,
            occupied_rows=observed_rows,
            window=window,
        )
        if not planned[0]:
            result = MessageResult(
                ok=False,
                identity=identity,
                reasons=planned[1],
                extraction=assembled,
            )
            self._write_checkpoint(result)
            return result
        plan = planned[2]
        operation = str(plan.get("operation") or "")
        table_row = str(plan.get("table_row") or "")
        entered: list[dict[str, str]] = []
        if operation != "skip":
            observed_row = self.workbook.observe_row(table_row)
            for cell in plan.get("cells") or []:
                if str(cell.get("action") or "") != "enter":
                    continue
                col = str(cell.get("table_col") or "")
                value = str(cell.get("value") or "")
                current = str(observed_row.get(col) or "")
                reply = self.workbook.enter_cell(
                    table_row,
                    col,
                    value,
                    allow_overwrite=bool(current and current != value),
                )
                if "outcome: verified_success" not in reply:
                    result = MessageResult(
                        ok=False,
                        identity=identity,
                        operation=operation,
                        table_row=table_row,
                        reasons=[reply.strip() or "Cell entry failed."],
                        entered=entered,
                        extraction=assembled,
                        plan=plan,
                    )
                    self._write_checkpoint(result)
                    return result
                entered.append({"table_row": table_row, "table_col": col, "value": value})
                observed_row = self.workbook.observe_row(table_row)
                if not cell_values_match(str(observed_row.get(col) or ""), value):
                    result = MessageResult(
                        ok=False,
                        identity=identity,
                        operation=operation,
                        table_row=table_row,
                        reasons=[f"Independent verification failed for {table_row}{col}."],
                        entered=entered,
                        extraction=assembled,
                        plan=plan,
                    )
                    self._write_checkpoint(result)
                    return result
        result = MessageResult(
            ok=True,
            identity=identity,
            operation=operation,
            table_row=table_row,
            entered=entered,
            extraction=assembled,
            plan=plan,
        )
        self._write_checkpoint(result)
        return result

    def _extract(
        self,
        *,
        identity: str,
        source_name: str,
        source_text: str,
    ) -> tuple[bool, list[str], dict[str, Any]]:
        reasons: list[str] = []
        prompt = extraction_prompt(
            skill_text=self.skill_text,
            source_name=source_name,
            source_text=source_text,
        )
        for _ in range(MAX_STAGE_ATTEMPTS):
            try:
                raw = self.model.complete(prompt, extraction_schema())
                payload = extract_extraction(raw)
            except (RuntimeError, ValueError) as exc:
                reasons = [str(exc)]
                continue
            assembled = assemble_extraction(
                payload,
                source_text=source_text,
                message_identity=identity,
                expected_source=source_name,
                require_value_grounding=True,
            )
            if assembled.ok:
                return True, [], assembled.extraction
            reasons = list(assembled.reasons)
            prompt = prompt + "\nPrevious extraction was rejected:\n" + "\n".join(reasons)
        return False, reasons, {}

    def _plan(
        self,
        *,
        source_name: str,
        extraction: dict[str, Any],
        headers: dict[str, str],
        occupied_rows: dict[str, dict[str, str]],
        window: str,
    ) -> tuple[bool, list[str], dict[str, Any]]:
        reasons: list[str] = []
        prompt = plan_prompt(
            skill_text=self.skill_text,
            source_name=source_name,
            extraction=extraction,
            headers=headers,
            occupied_rows=occupied_rows,
            window=window,
        )
        for _ in range(MAX_STAGE_ATTEMPTS):
            try:
                raw = self.model.complete(prompt, plan_schema())
                payload = extract_plan(raw)
            except (RuntimeError, ValueError) as exc:
                reasons = [str(exc)]
                continue
            resolved = resolve_semantic_operation(
                payload,
                headers=headers,
                rows=occupied_rows,
                extraction=extraction,
                expected_source=source_name,
            )
            plan = {
                "skill": "onboarding-register",
                "source": source_name,
                "window": window,
                "table_row": resolved.table_row,
                "operation": resolved.operation,
                "cells": resolved.cells,
            }
            observed_row = dict(occupied_rows.get(resolved.table_row) or {})
            consistency = check_record_plan_consistency(
                plan,
                extraction,
                observed_row=observed_row,
            )
            reasons = list(resolved.reasons) + consistency
            if resolved.ok and not consistency:
                return True, [], plan
            prompt = prompt + "\nPrevious plan was rejected:\n" + "\n".join(reasons)
        return False, reasons, {}

    def _write_checkpoint(self, result: MessageResult) -> None:
        payload = {
            "identity": result.identity,
            "ok": result.ok,
            "operation": result.operation,
            "table_row": result.table_row,
            "reasons": result.reasons,
            "entered": result.entered,
        }
        path = self.checkpoint_dir / f"{result.identity}.json"
        path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
