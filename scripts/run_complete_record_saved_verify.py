#!/usr/bin/env python3
"""Verification-only continuation for an already-exported complete-record workbook.

This script does not start unless LOCALPILOT_SAVED_VERIFY_APPROVED=1 and the
named approval file grants the verification task. It does not observe or mutate
the desktop, invoke a model, require a desktop lease, regenerate a plan, or
re-export a workbook.
"""

from __future__ import annotations

import hashlib
import json
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from localpilot.evaluation import load_evaluation
from localpilot.live_ports import FileApproval
from localpilot.register import read_xlsx_row, read_xlsx_verification_row, saved_row_failures

TASK_ID = "complete-register-record-saved-verify"
REQUIRED_BLANKS = ("salary", "bonus", "notes")


def env_path(name: str) -> Path:
    value = os.environ.get(name, "").strip()
    if not value:
        raise SystemExit(f"Missing required environment variable: {name}")
    return Path(value)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    if os.environ.get("LOCALPILOT_SAVED_VERIFY_APPROVED") != "1":
        raise SystemExit(
            "Refusing to start. Set LOCALPILOT_SAVED_VERIFY_APPROVED=1 only after operator approval."
        )
    approval = FileApproval(env_path("LOCALPILOT_APPROVAL_PATH"))
    if not approval.is_granted(TASK_ID):
        raise SystemExit("Approval file does not grant complete-register-record-saved-verify.")

    working = env_path("LOCALPILOT_WORKING_XLSX")
    original = env_path("LOCALPILOT_ORIGINAL_XLSX")
    skill = env_path("LOCALPILOT_SKILL_PATH")
    evaluation_path = env_path("LOCALPILOT_EVALUATION_PATH")
    blocked_task = env_path("LOCALPILOT_BLOCKED_TASK_PATH")
    evidence_dir = env_path("LOCALPILOT_EVIDENCE_DIR")
    expected_working = os.environ["LOCALPILOT_WORKING_SHA256"]
    expected_original = os.environ["LOCALPILOT_ORIGINAL_SHA256"]
    expected_skill = os.environ["LOCALPILOT_SKILL_SHA256"]
    evidence_dir.mkdir(parents=True, exist_ok=True)

    before = {
        "working": sha256(working),
        "original": sha256(original),
        "skill": sha256(skill),
    }
    evaluation = load_evaluation(evaluation_path)
    headers, decoded = read_xlsx_verification_row(working, 3)
    _raw_headers, raw = read_xlsx_row(working, 3)
    _row2_headers, working_row2 = read_xlsx_row(working, 2)
    _orig_headers, original_row2 = read_xlsx_row(original, 2)
    _orig3_headers, original_row3 = read_xlsx_row(original, 3)
    failures = saved_row_failures(working, 3, evaluation)
    blanks_ok = all(decoded.get(header, None) == "" for header in REQUIRED_BLANKS)
    priya_unchanged = working_row2 == original_row2
    original_row3_empty = all(value == "" for value in original_row3.values())
    after = {
        "working": sha256(working),
        "original": sha256(original),
        "skill": sha256(skill),
    }
    hashes_ok = (
        before["working"] == expected_working == after["working"]
        and before["original"] == expected_original == after["original"]
        and before["skill"] == expected_skill == after["skill"]
    )
    passed = (
        not failures
        and blanks_ok
        and priya_unchanged
        and original_row3_empty
        and hashes_ok
        and headers == list(evaluation.get("headers") or [])
    )
    blocked_payload = json.loads(blocked_task.read_text())
    result = {
        "task_id": TASK_ID,
        "kind": "verification_only_continuation",
        "passed": passed,
        "state": "completed" if passed else "blocked",
        "headers": headers,
        "saved_row3_raw": raw,
        "saved_row3_decoded": decoded,
        "saved_row_failures": failures,
        "required_blanks_preserved": blanks_ok,
        "priya_shah_unchanged": priya_unchanged,
        "original_row3_empty": original_row3_empty,
        "hashes_before": before,
        "hashes_after": after,
        "hashes_ok": hashes_ok,
        "preserved_blocked_execution": {
            "path": str(blocked_task),
            "state": blocked_payload.get("state"),
            "block_reason": blocked_payload.get("block_reason"),
        },
        "desktop_lease_used": False,
        "model_invoked": False,
        "gui_execution": False,
        "reexported": False,
        "verified_at": time.time(),
    }
    (evidence_dir / "verification-result.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    (evidence_dir / "preserved-blocked-execution.json").write_text(
        json.dumps(blocked_payload, indent=2, sort_keys=True) + "\n"
    )
    print(json.dumps(result, indent=2, sort_keys=True))
    raise SystemExit(0 if passed else 1)


if __name__ == "__main__":
    main()
