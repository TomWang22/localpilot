"""Thin execution controller around OpenClaw turns and independent verification."""

from __future__ import annotations

from typing import Any, Protocol

from localpilot.contract import (
    TERMINAL_STATES,
    UNCERTAIN_MUTATION_OUTCOMES,
    CompletionCriterion,
    Precondition,
    TaskContract,
    TaskRecord,
    TaskState,
    TurnRecord,
    VerificationResult,
)
from localpilot.store import FileTaskStore

CONTINUATION_PROMPT = (
    "The previous reply described an intended desktop step and made no structured "
    "tool call. The task is still incomplete. Call the next permitted structured "
    "desktop action now. Do not claim completion until independent verification "
    "succeeds."
)

NEXT_ACTION_PROMPT = (
    "The task is still incomplete after the recorded tool results. Call the next "
    "permitted structured desktop action from the latest observation. Do not claim "
    "completion until independent verification succeeds."
)


class OpenClawPort(Protocol):
    def run_turn(self, prompt: str) -> Any: ...


class DesktopPort(Protocol):
    def observe(self, source: str) -> dict[str, Any]: ...


class LeasePort(Protocol):
    def is_active(self) -> bool: ...


class ApprovalPort(Protocol):
    def is_granted(self, task_id: str) -> bool: ...


class ClockPort(Protocol):
    def time(self) -> float: ...


class ExecutionController:
    def __init__(
        self,
        *,
        openclaw: OpenClawPort,
        desktop: DesktopPort,
        lease: LeasePort,
        approval: ApprovalPort,
        clock: ClockPort,
        store: FileTaskStore,
    ) -> None:
        self.openclaw = openclaw
        self.desktop = desktop
        self.lease = lease
        self.approval = approval
        self.clock = clock
        self.store = store

    def create(self, contract: TaskContract) -> TaskRecord:
        now = self.clock.time()
        record = TaskRecord(
            contract=contract,
            state=TaskState.PENDING,
            created_at=now,
            updated_at=now,
        )
        self.store.save(record)
        return record

    def cancel(self, task_id: str) -> TaskRecord:
        record = self.store.load(task_id)
        if record.state not in TERMINAL_STATES:
            record.state = TaskState.CANCELLED
            self._touch(record)
        return record

    def start(self, task_id: str) -> TaskRecord:
        record = self.store.load(task_id)
        if record.state in TERMINAL_STATES:
            return record
        if record.started_at == 0.0:
            record.started_at = self.clock.time()
        prompt = self._initial_prompt(record.contract)
        while True:
            if self._timed_out(record):
                return self._fail(record, "Task timeout exceeded.")
            if record.contract.approval.required and not self.approval.is_granted(task_id):
                record.state = TaskState.AWAITING_APPROVAL
                self._touch(record)
                return record
            if record.contract.requires_lease and not self.lease.is_active():
                return self._block(record, "Desktop lease is not active.")
            if record.state == TaskState.PENDING:
                precondition_error = self._check_preconditions(record.contract)
                if precondition_error:
                    return self._block(record, precondition_error)
            if record.unresolved_mutations:
                return self._block(
                    record,
                    "An earlier desktop mutation is unresolved. Observe before any retry.",
                )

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

            if self._timed_out(record):
                return self._fail(record, "Task timeout exceeded.")

            policy_error = self._apply_tool_calls(record, recorded.tool_calls)
            if policy_error:
                if record.state == TaskState.FAILED:
                    return record
                return self._block(record, policy_error)

            if recorded.tool_calls:
                record.state = TaskState.VERIFYING
                record.verification = self._verify(record.contract)
                self._touch(record)
                if record.verification.passed:
                    record.state = TaskState.COMPLETED
                    self._touch(record)
                    return record
                if recorded.stop_reason == "toolUse":
                    prompt = NEXT_ACTION_PROMPT
                    continue
                return self._block(
                    record,
                    "OpenClaw turn completed without independently verified task completion.",
                )

            if self._is_prose_only_stop(recorded):
                if record.prose_only_continuations < 1:
                    record.prose_only_continuations += 1
                    prompt = CONTINUATION_PROMPT
                    self._touch(record)
                    continue
                return self._block(
                    record,
                    "Prose-only stop continued without a structured desktop action.",
                )

            record.state = TaskState.VERIFYING
            record.verification = self._verify(record.contract)
            self._touch(record)
            if record.verification.passed:
                record.state = TaskState.COMPLETED
                self._touch(record)
                return record
            return self._block(
                record,
                "OpenClaw turn completed without independently verified task completion.",
            )

    def _initial_prompt(self, contract: TaskContract) -> str:
        tools = ", ".join(contract.permitted_tools)
        apps = ", ".join(contract.permitted_applications)
        return (
            f"Objective: {contract.objective}\n"
            f"Permitted applications: {apps}\n"
            f"Permitted tools: {tools}\n"
            f"Procedure guidance: {contract.procedure.guidance}\n"
            "Call a permitted structured tool when desktop work is required. "
            "Do not claim completion until independent verification succeeds."
        )

    def _check_preconditions(self, contract: TaskContract) -> str:
        for precondition in contract.preconditions:
            error = self._evaluate_precondition(precondition)
            if error:
                return error
        return ""

    def _evaluate_precondition(self, precondition: Precondition) -> str:
        if precondition.kind == "lease_active":
            if not self.lease.is_active():
                return "Desktop lease is not active."
            return ""
        if precondition.kind == "observation_equals":
            observed = self.desktop.observe(precondition.source)
            actual = str(observed.get(precondition.field, ""))
            if actual != precondition.value:
                return (
                    f"Precondition failed for {precondition.source}."
                    f"{precondition.field}: expected {precondition.value!r}, "
                    f"got {actual!r}."
                )
            return ""
        return f"Unsupported precondition kind: {precondition.kind}"

    def _apply_tool_calls(self, record: TaskRecord, tool_calls: list[dict[str, Any]]) -> str:
        for call in tool_calls:
            name = str(call.get("name", ""))
            if name not in record.contract.permitted_tools:
                self._fail(record, f"Tool {name} is not permitted for this task.")
                return record.fail_reason
            arguments = call.get("arguments") or {}
            app = arguments.get("app")
            if app and app not in record.contract.permitted_applications:
                self._fail(record, f"Application {app} is not permitted for this task.")
                return record.fail_reason
            record.tool_calls.append(dict(call))
            if len(record.tool_calls) > record.contract.action_budget:
                return "Action budget exhausted before independent verification."
            if call.get("mutating") and self._is_uncertain_mutation(call):
                record.unresolved_mutations.append(dict(call))
                return (
                    "An earlier desktop mutation is unresolved. Observe before any retry."
                )
        self._touch(record)
        return ""

    def _is_uncertain_mutation(self, call: dict[str, Any]) -> bool:
        outcome = str(call.get("outcome", "unknown"))
        return outcome in UNCERTAIN_MUTATION_OUTCOMES or outcome != "verified_success"

    def _verify(self, contract: TaskContract) -> VerificationResult:
        evidence: list[dict[str, Any]] = []
        reasons: list[str] = []
        for criterion in contract.completion_criteria:
            item, reason = self._evaluate_criterion(criterion)
            evidence.append(item)
            if reason:
                reasons.append(reason)
        return VerificationResult(passed=not reasons, evidence=evidence, reasons=reasons)

    def _evaluate_criterion(
        self, criterion: CompletionCriterion
    ) -> tuple[dict[str, Any], str]:
        if criterion.kind != "observation_equals":
            item = {"kind": criterion.kind, "passed": False}
            return item, f"Unsupported completion criterion: {criterion.kind}"
        observed = self.desktop.observe(criterion.source)
        actual = str(observed.get(criterion.field, ""))
        passed = actual == criterion.value
        item = {
            "kind": criterion.kind,
            "source": criterion.source,
            "field": criterion.field,
            "expected": criterion.value,
            "actual": actual,
            "passed": passed,
        }
        if passed:
            return item, ""
        return item, (
            f"{criterion.source}.{criterion.field} is {actual!r}, expected {criterion.value!r}."
        )

    def _is_prose_only_stop(self, turn: TurnRecord) -> bool:
        return turn.stop_reason == "stop" and not turn.tool_calls and bool(turn.visible_text)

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
