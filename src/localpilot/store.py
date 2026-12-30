"""File-backed persistence for task records."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from localpilot.contract import (
    ApprovalRequirements,
    CompletionCriterion,
    LearnedProcedure,
    Precondition,
    TaskContract,
    TaskRecord,
    TaskState,
    TurnRecord,
    VerificationResult,
)


class FileTaskStore:
    def __init__(self, root: Path) -> None:
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)

    def path_for(self, task_id: str) -> Path:
        return self.root / f"{task_id}.json"

    def save(self, record: TaskRecord) -> None:
        path = self.path_for(record.contract.task_id)
        path.write_text(json.dumps(record.to_dict(), indent=2, sort_keys=True) + "\n")

    def load(self, task_id: str) -> TaskRecord:
        payload = json.loads(self.path_for(task_id).read_text())
        return record_from_dict(payload)


def record_from_dict(payload: dict[str, Any]) -> TaskRecord:
    contract_data = payload["contract"]
    procedure_data = contract_data["procedure"]
    contract = TaskContract(
        task_id=contract_data["task_id"],
        objective=contract_data["objective"],
        permitted_applications=tuple(contract_data["permitted_applications"]),
        permitted_tools=tuple(contract_data["permitted_tools"]),
        procedure=LearnedProcedure(
            procedure_id=procedure_data["procedure_id"],
            title=procedure_data["title"],
            guidance=procedure_data["guidance"],
            required_observations=tuple(procedure_data["required_observations"]),
            permitted_tools=tuple(procedure_data["permitted_tools"]),
        ),
        preconditions=tuple(Precondition(**item) for item in contract_data["preconditions"]),
        completion_criteria=tuple(
            CompletionCriterion(**item) for item in contract_data["completion_criteria"]
        ),
        action_budget=contract_data["action_budget"],
        timeout_seconds=contract_data["timeout_seconds"],
        approval=ApprovalRequirements(**contract_data["approval"]),
        requires_lease=contract_data["requires_lease"],
    )
    verification_data = payload.get("verification") or {}
    return TaskRecord(
        contract=contract,
        state=TaskState(payload["state"]),
        turns=[TurnRecord(**item) for item in payload.get("turns", [])],
        tool_calls=list(payload.get("tool_calls", [])),
        unresolved_mutations=list(payload.get("unresolved_mutations", [])),
        verification=VerificationResult(
            passed=bool(verification_data.get("passed", False)),
            evidence=list(verification_data.get("evidence", [])),
            reasons=list(verification_data.get("reasons", [])),
        ),
        prose_only_continuations=int(payload.get("prose_only_continuations", 0)),
        last_openclaw_status=payload.get("last_openclaw_status", ""),
        last_stop_reason=payload.get("last_stop_reason", ""),
        block_reason=payload.get("block_reason", ""),
        fail_reason=payload.get("fail_reason", ""),
        created_at=float(payload.get("created_at", 0.0)),
        updated_at=float(payload.get("updated_at", 0.0)),
        started_at=float(payload.get("started_at", 0.0)),
        plan=payload.get("plan"),
        raw_plan=payload.get("raw_plan"),
        plan_normalizations=list(payload.get("plan_normalizations") or []),
        extraction=payload.get("extraction"),
        raw_extraction=payload.get("raw_extraction"),
        extraction_transformations=list(payload.get("extraction_transformations") or []),
        schema_repairs=int(payload.get("schema_repairs") or 0),
        extract_repairs=int(payload.get("extract_repairs") or 0),
        checkpoints=dict(payload.get("checkpoints") or {}),
        stage=str(payload.get("stage") or ""),
        cell_recoveries=int(payload.get("cell_recoveries") or 0),
    )
