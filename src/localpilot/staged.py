"""Staged complete-register controller with plan persistence, checkpoints, and resume."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Protocol

from localpilot.contract import (
    TERMINAL_STATES,
    ApprovalRequirements,
    CompletionCriterion,
    LearnedProcedure,
    Precondition,
    TaskContract,
    TaskRecord,
    TaskState,
    TurnRecord,
)
from localpilot.evaluation import compare_row
from localpilot.execution import cell_entry_prompt, cell_values_match, pending_enter_cells
from localpilot.outcomes import classify_act_outcome, requires_independent_readback
from localpilot.extract import (
    EXTRACTION_PROMPT,
    assemble_extraction,
    check_plan_consistency,
    extract_extraction,
    extraction_schema_text,
)
from localpilot.plan import canonicalize_plan, extract_plan, plan_schema_text, validate_plan
from localpilot.store import FileTaskStore

PERMITTED_TOOLS = (
    "skills_read",
    "read",
    "desktop__observe",
    "desktop__enter_cell",
    "session_status",
)
PLANNING_TOOLS = (
    "skills_read",
    "read",
    "session_status",
)
MAX_TURNS = 80


class OpenClawPort(Protocol):
    def run_turn(self, prompt: str) -> Any: ...


class RegisterPort(Protocol):
    def observe_headers(self) -> dict[str, str]: ...
    def observe_row(self, table_row: str) -> dict[str, str]: ...
    def read_saved_row(self) -> dict[str, str]: ...


class ExportPort(Protocol):
    def export(self) -> Any: ...


class LeasePort(Protocol):
    def is_active(self) -> bool: ...


class ApprovalPort(Protocol):
    def is_granted(self, task_id: str) -> bool: ...


class ClockPort(Protocol):
    def time(self) -> float: ...


class SourcePort(Protocol):
    def read_teaching(self) -> str: ...
    def message_identity(self) -> str: ...


def default_contract(task_id: str, *, plan_only: bool = False) -> TaskContract:
    tools = PLANNING_TOOLS if plan_only else PERMITTED_TOOLS
    return TaskContract(
        task_id=task_id,
        objective=(
            "Create one complete onboarding-register record on row 3 from TEACH-002, "
            "preserving the existing name cell and leaving missing values blank."
        ),
        permitted_applications=("Numbers",),
        permitted_tools=tools,
        procedure=LearnedProcedure(
            procedure_id="onboarding-register",
            title="Retrieve the saved onboarding-register skill",
            guidance=(
                "Retrieve the saved skill, read the teaching message, extract source "
                "facts, and map those facts onto the independently observed headers."
            ),
            required_observations=("numbers-headers", "numbers-row-3"),
            permitted_tools=tools,
        ),
        preconditions=() if plan_only else (Precondition(kind="lease_active"),),
        completion_criteria=(CompletionCriterion(kind="register_row"),),
        action_budget=400,
        timeout_seconds=3600,
        approval=ApprovalRequirements(required=True, reason="Supervised complete-record assignment."),
        requires_lease=not plan_only,
    )


class StagedRegisterController:
    def __init__(
        self,
        *,
        openclaw: OpenClawPort,
        register: RegisterPort,
        exporter: ExportPort,
        lease: LeasePort,
        approval: ApprovalPort,
        clock: ClockPort,
        store: FileTaskStore,
        evaluation: dict[str, Any],
        source: SourcePort,
        context_limit: int = 16384,
        task_id: str = "complete-register-record",
        plan_only: bool = False,
        cell_target_path: str | None = None,
    ) -> None:
        self.openclaw = openclaw
        self.register = register
        self.exporter = exporter
        self.lease = lease
        self.approval = approval
        self.clock = clock
        self.store = store
        self.evaluation = evaluation
        self.source = source
        self.context_limit = context_limit
        self.task_id = task_id
        self.plan_only = plan_only
        self.cell_target_path = cell_target_path

    def create(self) -> TaskRecord:
        now = self.clock.time()
        record = TaskRecord(
            contract=default_contract(self.task_id, plan_only=self.plan_only),
            state=TaskState.PENDING,
            created_at=now,
            updated_at=now,
            stage="extract",
            checkpoints={},
        )
        self.store.save(record)
        return record

    def start(self) -> TaskRecord:
        record = self.store.load(self.task_id)
        if record.state in TERMINAL_STATES:
            return record
        if record.started_at == 0.0:
            record.started_at = self.clock.time()
        if record.plan:
            record.stage = "execute"
            mismatch = self._recheck_checkpoints(record)
            if mismatch:
                return self._block(record, mismatch)
            prepared = self._prepare_execute_state(record)
            if prepared:
                return self._block(record, prepared)
            if self._plan_observed(record):
                return self._finish(record)
        if record.extraction and record.stage == "extract":
            record.stage = "map"
        if self.plan_only and record.stage == "planned" and record.plan:
            return record
        turns = 0
        while turns < MAX_TURNS:
            turns += 1
            if self._timed_out(record):
                return self._fail(record, "Task timeout exceeded.")
            if record.contract.approval.required and not self.approval.is_granted(self.task_id):
                record.state = TaskState.AWAITING_APPROVAL
                self._touch(record)
                return record
            if record.contract.requires_lease and not self.lease.is_active():
                return self._block(record, "Desktop lease is not active.")
            if record.unresolved_mutations:
                reconciled = self._reconcile_unresolved(record)
                if reconciled:
                    return self._block(record, reconciled)
            pre_row = None
            if record.stage == "execute" and record.plan:
                pre_row = self.register.observe_row("3")
                self._publish_cell_target(record)
            prompt = self._prompt(record)
            record.state = TaskState.RUNNING
            self._touch(record)
            turn = self.openclaw.run_turn(prompt)
            recorded = TurnRecord(
                prompt=prompt,
                visible_text=getattr(turn, "visible_text", ""),
                stop_reason=getattr(turn, "stop_reason", ""),
                output_tokens=int(getattr(turn, "output_tokens", 0) or 0),
                tool_calls=list(getattr(turn, "tool_calls", []) or []),
                openclaw_status=getattr(turn, "openclaw_status", "ok"),
            )
            record.turns.append(recorded)
            record.last_openclaw_status = recorded.openclaw_status
            record.last_stop_reason = recorded.stop_reason
            self._touch(record)
            policy_error = self._apply_tool_calls(record, recorded.tool_calls)
            if policy_error:
                return self._block(record, policy_error)
            if record.stage == "extract":
                finished = self._handle_extract_turn(record, recorded)
                if finished is not None:
                    return finished
                continue
            if record.stage == "map":
                finished = self._handle_map_turn(record, recorded)
                if finished is not None:
                    return finished
                continue
            if self.plan_only and record.stage == "planned":
                return record
            finished = self._handle_execute_turn(record, recorded, pre_row=pre_row)
            if finished is not None:
                return finished
        return self._block(record, "Turn budget exhausted before independent verification.")

    def _prompt(self, record: TaskRecord) -> str:
        if record.plan and record.stage in {"execute", "planned"}:
            pending = pending_enter_cells(record.plan, record.checkpoints)
            if not pending:
                return (
                    "The persisted plan has no remaining enter cells. "
                    "Do not change any cell. Independent verification will decide completion."
                )
            return cell_entry_prompt(
                pending[0],
                continuation=record.prose_only_continuations > 0,
                context_limit=self.context_limit,
                window=str((record.plan or {}).get("window") or ""),
                table_row=str((record.plan or {}).get("table_row") or ""),
            )
        if record.stage == "extract" or not record.extraction:
            prefix = (
                "The previous extraction failed schema or source-grounding checks. "
                "Repair only the JSON schema or evidence. Do not invent values.\n"
                if record.extract_repairs
                else ""
            )
            return f"{prefix}{EXTRACTION_PROMPT}\n{extraction_schema_text()}"
        if record.stage == "map" or not record.plan:
            return self._map_prompt(record, repair=record.schema_repairs > 0)
        pending = pending_enter_cells(record.plan, record.checkpoints)
        if not pending:
            return (
                "The persisted plan has no remaining enter cells. "
                "Do not change any cell. Independent verification will decide completion."
            )
        return cell_entry_prompt(
            pending[0],
            continuation=record.prose_only_continuations > 0,
            context_limit=self.context_limit,
            window=str((record.plan or {}).get("window") or ""),
            table_row=str((record.plan or {}).get("table_row") or ""),
        )

    def _map_prompt(self, record: TaskRecord, *, repair: bool) -> str:
        observed = self.register.observe_headers()
        headers = [
            f"{chr(ord('A') + index)} {observed[chr(ord('A') + index)]}"
            for index in range(17)
            if chr(ord("A") + index) in observed
        ]
        preserved = self.register.observe_row("3").get("A", "")
        prefix = (
            "The previous plan failed schema or consistency checking. "
            "Repair only the JSON schema or mapping. Do not invent values.\n"
            if repair
            else ""
        )
        return (
            f"{prefix}"
            "Map your extracted facts onto the independently observed workbook headers.\n"
            f"Observed headers:\n" + "\n".join(headers) + "\n"
            f"Independently observed name cell: {preserved}\n"
            f"Extracted facts:\n{json.dumps(record.extraction, sort_keys=True)}\n"
            f"Accepted plan schema:\n{plan_schema_text()}\n"
            "Mapped spreadsheet values must stay consistent with the extracted facts. "
            "Leave missing or inapplicable facts blank. Do not read any evaluation file."
        )

    def _handle_extract_turn(self, record: TaskRecord, recorded: TurnRecord) -> TaskRecord | None:
        names = {str(call.get("name") or "") for call in record.tool_calls}
        text = recorded.visible_text or ""
        if "{" in text:
            try:
                payload = extract_extraction(text)
            except ValueError:
                return self._block(record, "The returned extraction was not valid JSON.")
            if "skills_read" not in names or "read" not in names:
                return self._block(record, "The extraction was returned before the required source reads.")
            assembled = assemble_extraction(
                payload,
                source_text=self.source.read_teaching(),
                message_identity=self.source.message_identity(),
            )
            record.raw_extraction = assembled.raw_extraction
            record.extraction_transformations = list(assembled.transformations)
            if not assembled.ok:
                record.extraction = None
                return self._reject_extract_or_repair(
                    record,
                    "The returned extraction failed structured validation.",
                )
            record.extraction = assembled.extraction
            record.stage = "map"
            self._touch(record)
            return None
        if recorded.tool_calls:
            return None
        return self._block(record, "Extraction stage ended without structured facts.")

    def _handle_map_turn(self, record: TaskRecord, recorded: TurnRecord) -> TaskRecord | None:
        text = recorded.visible_text or ""
        if "{" not in text:
            if recorded.tool_calls:
                return None
            return self._block(record, "Plan stage ended without a structured plan.")
        try:
            payload = extract_plan(text)
        except ValueError:
            return self._reject_or_repair(record, "The returned plan was not valid JSON.")
        observed = self.register.observe_headers()
        headers = [
            observed[chr(ord("A") + index)]
            for index in range(17)
            if chr(ord("A") + index) in observed
        ]
        if len(headers) != 17:
            return None
        preserved = self.register.observe_row("3").get("A", "")
        canonical = canonicalize_plan(payload, observed_headers=headers)
        record.raw_plan = canonical.raw_plan
        record.plan_normalizations = list(canonical.normalizations)
        result = (
            validate_plan(canonical.plan, observed_headers=headers, preserved_name=preserved)
            if canonical.ok
            else canonical
        )
        consistency = (
            check_plan_consistency(result.plan, record.extraction or {})
            if result.ok
            else ["Plan schema is invalid."]
        )
        if not canonical.ok or not result.ok or consistency:
            record.plan = None
            reason = "The returned plan failed structured validation."
            if result.ok and consistency:
                reason = "The returned plan was inconsistent with the extracted facts."
            return self._reject_or_repair(record, reason)
        record.plan = result.plan
        record.stage = "planned" if self.plan_only else "execute"
        self._touch(record)
        if self.plan_only:
            record.state = TaskState.PENDING
            self._touch(record)
            return record
        return None

    def _reject_extract_or_repair(self, record: TaskRecord, reason: str) -> TaskRecord | None:
        if record.extract_repairs < 1:
            record.extract_repairs += 1
            record.extraction = None
            record.stage = "extract"
            self._touch(record)
            return None
        return self._block(record, reason)

    def _reject_or_repair(self, record: TaskRecord, reason: str) -> TaskRecord | None:
        if record.schema_repairs < 1:
            record.schema_repairs += 1
            record.plan = None
            record.stage = "map"
            self._touch(record)
            return None
        return self._block(record, reason)

    def _handle_execute_turn(
        self,
        record: TaskRecord,
        recorded: TurnRecord,
        *,
        pre_row: dict[str, str] | None = None,
    ) -> TaskRecord | None:
        observed = self.register.observe_row("3")
        safety = self._execute_safety_error(record, observed, pre_row=pre_row)
        if safety:
            return self._block(record, safety)
        mutated = pre_row is not None and observed != pre_row
        if not recorded.tool_calls and mutated:
            return self._block(
                record,
                "A desktop mutation was observed after a no-tool response. The result is uncertain.",
            )
        pending = pending_enter_cells(record.plan, record.checkpoints)
        current = pending[0] if pending else None
        pending_readback = any(
            requires_independent_readback(str(call.get("outcome") or ""))
            for call in recorded.tool_calls
            if str(call.get("name") or "") in {"desktop__act", "desktop__enter_cell"}
        )
        rejected = any(
            classify_act_outcome(str(call.get("outcome") or "")) == "pre_dispatch_rejection"
            for call in recorded.tool_calls
            if str(call.get("name") or "") in {"desktop__act", "desktop__enter_cell"}
        )
        if current is not None:
            col = str(current.get("table_col") or "")
            planned = str(current.get("value") or "")
            actual = observed.get(col, "")
            if cell_values_match(actual, planned):
                self._write_checkpoint(record, current, actual)
                record.prose_only_continuations = 0
                record.cell_recoveries = 0
                record.unresolved_mutations = []
                self._touch(record)
            elif actual != "":
                return self._block(
                    record,
                    f"Incorrect value in cell {col}: independently observed {actual!r}.",
                )
            elif pending_readback or rejected:
                record.unresolved_mutations = []
                if record.cell_recoveries < 1:
                    record.cell_recoveries += 1
                    self._touch(record)
                    return None
                return self._block(
                    record,
                    "The current cell was not independently committed after bounded recovery.",
                )
        if self._plan_observed(record):
            return self._finish(record)
        if recorded.tool_calls:
            return None
        if record.prose_only_continuations < 1:
            record.prose_only_continuations += 1
            self._touch(record)
            return None
        return self._block(
            record,
            "Repeated no-tool response after one corrective continuation.",
        )

    def _prepare_execute_state(self, record: TaskRecord) -> str:
        if not record.plan:
            return "No persisted plan is available for execution."
        observed = self.register.observe_row("3")
        for cell in record.plan.get("cells", []):
            col = str(cell.get("table_col") or "")
            action = str(cell.get("action") or "")
            planned = str(cell.get("value") or "")
            if col not in observed:
                if action == "preserve":
                    return "Preserved name cell was not independently observed before execution."
                continue
            actual = observed.get(col, "")
            if action == "preserve":
                if not cell_values_match(actual, planned):
                    return "Preserved name cell changed before execution."
                self._write_checkpoint(record, cell, actual)
                continue
            if action == "leave_blank":
                if actual != "":
                    return f"Required blank cell {col} is not empty."
                self._write_checkpoint(record, cell, actual)
                continue
            if action == "enter" and cell_values_match(actual, planned):
                self._write_checkpoint(record, cell, actual)
                continue
            if action == "enter" and actual != "":
                return f"Incorrect value in cell {col}: independently observed {actual!r}."
        self._touch(record)
        return ""

    def _execute_safety_error(
        self,
        record: TaskRecord,
        observed: dict[str, str],
        *,
        pre_row: dict[str, str] | None,
    ) -> str:
        if not record.plan:
            return "No persisted plan is available for execution."
        pending = pending_enter_cells(record.plan, record.checkpoints)
        current_col = str(pending[0].get("table_col") or "") if pending else ""
        baseline = pre_row or {}
        for cell in record.plan.get("cells", []):
            col = str(cell.get("table_col") or "")
            action = str(cell.get("action") or "")
            planned = str(cell.get("value") or "")
            actual = observed.get(col, "")
            if action == "preserve" and not cell_values_match(actual, planned):
                return "Preserved name cell changed during execution."
            if action == "leave_blank" and actual != "":
                return f"Required blank cell {col} changed during execution."
            if col in record.checkpoints:
                expected = str((record.checkpoints.get(col) or {}).get("value") or "")
                if not cell_values_match(actual, expected):
                    return f"Checkpoint {col} no longer matches the independently observed value."
            if (
                col != current_col
                and col not in record.checkpoints
                and baseline
                and actual != baseline.get(col, "")
            ):
                return f"Unauthorized change outside the target cell: {col}."
        return ""

    def _write_checkpoint(self, record: TaskRecord, cell: dict[str, Any], actual: str) -> None:
        col = str(cell.get("table_col") or "")
        headers = self.register.observe_headers()
        record.checkpoints[col] = {
            "value": actual,
            "table_row": "3",
            "header": headers.get(col, str(cell.get("header") or "")),
        }

    def _recheck_checkpoints(self, record: TaskRecord) -> str:
        observed = self.register.observe_row("3")
        preserved = ""
        if record.plan:
            for cell in record.plan.get("cells", []):
                if cell.get("table_col") == "A":
                    preserved = str(cell.get("value") or "")
        if preserved and observed.get("A", "") != preserved:
            return "Preserved name cell changed before resume."
        for col, checkpoint in (record.checkpoints or {}).items():
            expected = str((checkpoint or {}).get("value") or "")
            if col not in observed:
                return f"Checkpoint {col} was not independently re-observed."
            actual = observed.get(col, "")
            if actual != expected:
                return f"Checkpoint {col} no longer matches the independently observed value."
        return ""

    def _plan_observed(self, record: TaskRecord) -> bool:
        if not record.plan:
            return False
        observed = self.register.observe_row("3")
        for cell in record.plan.get("cells", []):
            col = str(cell.get("table_col") or "")
            if col not in observed:
                return False
            if not cell_values_match(observed.get(col, ""), str(cell.get("value") or "")):
                return False
        return True

    def _finish(self, record: TaskRecord) -> TaskRecord:
        record.state = TaskState.VERIFYING
        self._touch(record)
        if not self._plan_observed(record):
            return self._block(record, "The complete row was not independently verified before export.")
        exported = self.exporter.export()
        if not getattr(exported, "ok", False):
            return self._block(record, getattr(exported, "reason", "") or "Controlled export failed.")
        observed = self.register.observe_row("3")
        headers = self.register.observe_headers()
        actual = {headers[col]: observed.get(col, "") for col in headers}
        failures = compare_row(actual, self.evaluation)
        saved = {}
        reader = getattr(self.register, "read_saved_row", None)
        if callable(reader):
            saved = reader() or {}
        workbook_failures = []
        for cell in (record.plan or {}).get("cells") or []:
            header = str(cell.get("header") or "")
            expected = str(cell.get("value") or "")
            got = "" if saved.get(header) is None else str(saved.get(header))
            if not cell_values_match(got, expected):
                workbook_failures.append(f"{header}: {got!r} != {expected!r}")
        record.verification.evidence = [
            {"kind": "gui_row", "passed": not failures},
            {"kind": "saved_workbook", "passed": not workbook_failures, "failures": workbook_failures},
        ]
        record.verification.passed = not failures and not workbook_failures
        record.verification.reasons = failures + workbook_failures
        if workbook_failures:
            return self._block(record, "Independent saved workbook verification failed.")
        if failures:
            return self._block(record, "Independent evaluation did not match the completed row.")
        record.state = TaskState.COMPLETED
        self._touch(record)
        return record

    def _apply_tool_calls(self, record: TaskRecord, tool_calls: list[dict[str, Any]]) -> str:
        for call in tool_calls:
            name = str(call.get("name", ""))
            if name not in record.contract.permitted_tools:
                record.state = TaskState.FAILED
                record.fail_reason = f"Tool {name} is not permitted for this task."
                self._touch(record)
                return record.fail_reason
            record.tool_calls.append(dict(call))
            if len(record.tool_calls) > record.contract.action_budget:
                return "Action budget exhausted before independent verification."
            if name in {"desktop__act", "desktop__enter_cell"}:
                classified = classify_act_outcome(str(call.get("outcome", "unknown")))
                if classified == "uncertain":
                    record.unresolved_mutations.append(dict(call))
                    return "An earlier desktop mutation is unresolved. Observe before any retry."
                if classified == "dispatched_unverified":
                    record.unresolved_mutations.append(dict(call))
        self._touch(record)
        return ""

    def _reconcile_unresolved(self, record: TaskRecord) -> str:
        observed = self.register.observe_row("3")
        pending = pending_enter_cells(record.plan, record.checkpoints)
        current = pending[0] if pending else None
        if current is None:
            record.unresolved_mutations = []
            self._touch(record)
            return ""
        col = str(current.get("table_col") or "")
        planned = str(current.get("value") or "")
        actual = observed.get(col, "")
        if cell_values_match(actual, planned):
            self._write_checkpoint(record, current, actual)
            record.unresolved_mutations = []
            record.cell_recoveries = 0
            self._touch(record)
            return ""
        if actual != "":
            return f"Incorrect value in cell {col}: independently observed {actual!r}."
        return "A dispatched desktop operation remains unverified after independent observation."

    def _publish_cell_target(self, record: TaskRecord) -> None:
        path = getattr(self, "cell_target_path", None)
        if path is None:
            return
        pending = pending_enter_cells(record.plan, record.checkpoints)
        if pending:
            payload = dict(pending[0])
            payload["window"] = str((record.plan or {}).get("window") or "")
            payload["table_row"] = str((record.plan or {}).get("table_row") or payload.get("table_row") or "")
            payload["preserved_cols"] = ["A"]
        else:
            payload = {"action": "none"}
        Path(path).write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")

    def _timed_out(self, record: TaskRecord) -> bool:
        if record.started_at == 0.0:
            return False
        return (self.clock.time() - record.started_at) > record.contract.timeout_seconds

    def _block(self, record: TaskRecord, reason: str) -> TaskRecord:
        record.state = TaskState.BLOCKED
        record.block_reason = reason
        self._touch(record)
        return record

    def _fail(self, record: TaskRecord, reason: str) -> TaskRecord:
        record.state = TaskState.FAILED
        record.fail_reason = reason
        self._touch(record)
        return record

    def _touch(self, record: TaskRecord) -> None:
        record.updated_at = self.clock.time()
        self.store.save(record)
