"""Controller-managed incremental cell execution helpers.

These helpers derive pending GUI operations from a persisted plan. They do not
perform desktop mutations or write spreadsheet cells.
"""

from __future__ import annotations

from typing import Any

WINDOW = "New-Hire-Onboarding-Register-WORKING"
TABLE_ROW = "3"


def pending_enter_cells(
    plan: dict[str, Any] | None,
    checkpoints: dict[str, Any] | None = None,
) -> list[dict[str, Any]]:
    pending: list[dict[str, Any]] = []
    done = checkpoints or {}
    for cell in (plan or {}).get("cells") or []:
        if str(cell.get("action") or "") != "enter":
            continue
        col = str(cell.get("table_col") or "")
        if col and col not in done:
            pending.append(cell)
    return pending


def cell_values_match(actual: str, expected: str) -> bool:
    left = "" if actual is None else str(actual)
    right = "" if expected is None else str(expected)
    if left == right:
        return True
    if left == "" or right == "":
        return False
    try:
        return float(left) == float(right)
    except (TypeError, ValueError):
        return False


def cell_entry_prompt(
    cell: dict[str, Any],
    *,
    continuation: bool = False,
    context_limit: int = 16384,
) -> str:
    col = str(cell.get("table_col") or "")
    header = str(cell.get("header") or "")
    value = str(cell.get("value") or "")
    prefix = ""
    if continuation:
        prefix = (
            "The previous reply described an intended step and made no tool call. "
            "Independent observation confirms that no cell changed. "
            "Perform the same single-cell entry now using the desktop tools.\n"
        )
    return (
        f"{prefix}"
        f"Enter one authorized row-3 cell in the Numbers window {WINDOW}.\n"
        f"Target table_row={TABLE_ROW} table_col={col}, header {header}. "
        f"Enter the value {value}. Preserve column A. "
        "Leave required blank cells unchanged. Do not change any other cell.\n"
        "Call desktop__enter_cell with table_row=3, "
        f"table_col={col}, and value {value}. "
        "That compound operation owns observe, editor open or resume, type, "
        "editor verification, Return, and committed-cell verification. "
        "Do not call desktop__act. Do not treat uncommitted editor text as a committed cell value. "
        "If the operation fails or is unverified, stop and quote the reply without retrying. "
        "Do not save or export. Do not claim completion of the full row.\n"
        f"Context limit: {context_limit}."
    )
