#!/usr/bin/env python3
"""Supervised complete-record controller execution.

This script does not start unless LOCALPILOT_COMPLETE_RECORD_APPROVED=1 and the
named approval file grants the task. It does not override the model, disable
authentication, write spreadsheet cells through document APIs, or reveal
evaluation answers to the agent.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from localpilot.evaluation import load_evaluation
from localpilot.live_ports import FileApproval, FileLease, FileTeachingSource, SystemClock
from localpilot.numbers_live import LiveRegisterObserver, numbers_export_runner
from localpilot.openclaw_gateway import OpenClawGatewayClient
from localpilot.save_export import ControlledWorkbookExport
from localpilot.staged import StagedRegisterController
from localpilot.store import FileTaskStore

TASK_ID = "complete-register-record"


def env_path(name: str) -> Path:
    value = os.environ.get(name, "").strip()
    if not value:
        raise SystemExit(f"Missing required environment variable: {name}")
    return Path(value)


def observe_rows(helper: Path, rows: str) -> str:
    completed = subprocess.run(
        [sys.executable, str(helper), rows],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        timeout=45,
        check=False,
    )
    if completed.returncode != 0:
        raise RuntimeError(completed.stderr.strip() or completed.stdout.strip() or "observe failed")
    return completed.stdout


def main() -> None:
    if os.environ.get("LOCALPILOT_COMPLETE_RECORD_APPROVED") != "1":
        raise SystemExit(
            "Refusing to start. Set LOCALPILOT_COMPLETE_RECORD_APPROVED=1 only after operator approval."
        )
    evaluation = load_evaluation(env_path("LOCALPILOT_EVALUATION_PATH"))
    helper = env_path("LOCALPILOT_OBSERVE_HELPER")
    working = env_path("LOCALPILOT_WORKING_XLSX")
    original = env_path("LOCALPILOT_ORIGINAL_XLSX")
    original_sha256 = os.environ["LOCALPILOT_ORIGINAL_SHA256"]
    store = FileTaskStore(env_path("LOCALPILOT_TASK_STORE"))
    approval = FileApproval(env_path("LOCALPILOT_APPROVAL_PATH"))
    if not approval.is_granted(TASK_ID):
        raise SystemExit("Approval file does not grant complete-register-record.")
    client = OpenClawGatewayClient(
        cli_prefix=[os.environ["LOCALPILOT_OPENCLAW_NODE"], os.environ["LOCALPILOT_OPENCLAW_ENTRY"]],
        session_key=os.environ["LOCALPILOT_SESSION_KEY"],
        timeout_seconds=int(os.environ.get("LOCALPILOT_TURN_TIMEOUT", "180")),
        thinking="off",
    )
    exporter = ControlledWorkbookExport(
        document_name="New-Hire-Onboarding-Register-WORKING",
        working_path=working,
        original_path=original,
        original_sha256=original_sha256,
        runner=numbers_export_runner,
    )
    target_path = os.environ.get("LOCALPILOT_CELL_TARGET_PATH", "").strip()
    controller = StagedRegisterController(
        openclaw=client,
        register=LiveRegisterObserver(
            lambda rows: observe_rows(helper, rows),
            working_path=working,
            saved_row=3,
        ),
        exporter=exporter,
        lease=FileLease(env_path("LOCALPILOT_LEASE_PATH")),
        approval=approval,
        clock=SystemClock(),
        store=store,
        evaluation=evaluation,
        source=FileTeachingSource(env_path("LOCALPILOT_TEACHING_PATH")),
        context_limit=16384,
        task_id=TASK_ID,
        cell_target_path=target_path or None,
    )
    if not store.path_for(TASK_ID).exists():
        controller.create()
    record = controller.start()
    print(json.dumps(record.to_dict(), indent=2, sort_keys=True))
    raise SystemExit(0 if record.state.value in {"completed", "blocked", "awaiting_approval"} else 1)


if __name__ == "__main__":
    main()
