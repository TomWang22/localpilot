"""Shared task-contract builders for Phase 1 tests."""

from __future__ import annotations

from localpilot.contract import (
    ApprovalRequirements,
    CompletionCriterion,
    LearnedProcedure,
    Precondition,
    TaskContract,
)


def calculator_procedure() -> LearnedProcedure:
    return LearnedProcedure(
        procedure_id="taught-calculator-to-note",
        title="Use Calculator, then write the result into a note",
        guidance=(
            "Observe the approved applications. Choose the next structured desktop "
            "action from the latest observation. Verify the visible result before "
            "claiming completion."
        ),
        required_observations=("calculator", "textedit", "disk"),
        permitted_tools=("desktop__observe", "desktop__act"),
    )


def calculator_contract(**overrides: object) -> TaskContract:
    values: dict[str, object] = {
        "task_id": "task-calc-1",
        "objective": (
            "Use Calculator to multiply 12 by 5. Write the Calculator result into "
            "calc-note.txt as the single line Total: followed by that result, then "
            "save the document. Leave Calculator showing the result."
        ),
        "permitted_applications": ("Calculator", "TextEdit"),
        "permitted_tools": ("desktop__observe", "desktop__act"),
        "procedure": calculator_procedure(),
        "preconditions": (
            Precondition(kind="lease_active"),
            Precondition(
                kind="observation_equals",
                source="calculator",
                field="display_normalized",
                value="0",
            ),
            Precondition(
                kind="observation_equals",
                source="textedit",
                field="text",
                value="",
            ),
        ),
        "completion_criteria": (
            CompletionCriterion(
                kind="observation_equals",
                source="calculator",
                field="display_normalized",
                value="60",
            ),
            CompletionCriterion(
                kind="observation_equals",
                source="textedit",
                field="text",
                value="Total: 60",
            ),
            CompletionCriterion(
                kind="observation_equals",
                source="disk",
                field="text",
                value="Total: 60",
            ),
        ),
        "action_budget": 8,
        "timeout_seconds": 120,
        "approval": ApprovalRequirements(required=False, reason=""),
        "requires_lease": True,
    }
    values.update(overrides)
    return TaskContract(**values)  # type: ignore[arg-type]


INCOMPLETE_OBSERVATIONS = {
    "calculator": {"display": "\u200e0", "display_normalized": "0"},
    "textedit": {"text": ""},
    "disk": {"text": ""},
}

COMPLETE_OBSERVATIONS = {
    "calculator": {"display": "\u200e60", "display_normalized": "60"},
    "textedit": {"text": "Total: 60"},
    "disk": {"text": "Total: 60"},
}
