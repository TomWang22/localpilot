"""Generic task contract, learned-procedure guidance, and persistent states."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from enum import Enum
from typing import Any


class TaskState(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    AWAITING_APPROVAL = "awaiting_approval"
    VERIFYING = "verifying"
    COMPLETED = "completed"
    BLOCKED = "blocked"
    FAILED = "failed"
    CANCELLED = "cancelled"


TERMINAL_STATES = {
    TaskState.COMPLETED,
    TaskState.BLOCKED,
    TaskState.FAILED,
    TaskState.CANCELLED,
}

UNCERTAIN_MUTATION_OUTCOMES = {
    "unknown",
    "cancelled",
    "timeout",
    "verified_failure",
}


@dataclass(frozen=True)
class LearnedProcedure:
    """Reusable procedure guidance. This is not an executable skill store."""

    procedure_id: str
    title: str
    guidance: str
    required_observations: tuple[str, ...]
    permitted_tools: tuple[str, ...]


@dataclass(frozen=True)
class Precondition:
    kind: str
    source: str = ""
    field: str = ""
    value: str = ""


@dataclass(frozen=True)
class CompletionCriterion:
    kind: str
    source: str = ""
    field: str = ""
    value: str = ""


@dataclass(frozen=True)
class ApprovalRequirements:
    required: bool
    reason: str = ""


@dataclass(frozen=True)
class TaskContract:
    task_id: str
    objective: str
    permitted_applications: tuple[str, ...]
    permitted_tools: tuple[str, ...]
    procedure: LearnedProcedure
    preconditions: tuple[Precondition, ...]
    completion_criteria: tuple[CompletionCriterion, ...]
    action_budget: int
    timeout_seconds: int
    approval: ApprovalRequirements
    requires_lease: bool = True


@dataclass
class TurnRecord:
    prompt: str
    visible_text: str
    stop_reason: str
    output_tokens: int
    tool_calls: list[dict[str, Any]]
    openclaw_status: str


@dataclass
class VerificationResult:
    passed: bool
    evidence: list[dict[str, Any]] = field(default_factory=list)
    reasons: list[str] = field(default_factory=list)


@dataclass
class TaskRecord:
    contract: TaskContract
    state: TaskState
    turns: list[TurnRecord] = field(default_factory=list)
    tool_calls: list[dict[str, Any]] = field(default_factory=list)
    unresolved_mutations: list[dict[str, Any]] = field(default_factory=list)
    verification: VerificationResult = field(
        default_factory=lambda: VerificationResult(passed=False)
    )
    prose_only_continuations: int = 0
    last_openclaw_status: str = ""
    last_stop_reason: str = ""
    block_reason: str = ""
    fail_reason: str = ""
    created_at: float = 0.0
    updated_at: float = 0.0
    started_at: float = 0.0
    plan: dict[str, Any] | None = None
    raw_plan: dict[str, Any] | None = None
    plan_normalizations: list[dict[str, Any]] = field(default_factory=list)
    extraction: dict[str, Any] | None = None
    raw_extraction: dict[str, Any] | None = None
    extraction_transformations: list[dict[str, Any]] = field(default_factory=list)
    schema_repairs: int = 0
    extract_repairs: int = 0
    checkpoints: dict[str, Any] = field(default_factory=dict)
    stage: str = ""
    cell_recoveries: int = 0

    def to_dict(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["state"] = self.state.value
        return payload
