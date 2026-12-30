#!/usr/bin/env python3
"""Supervised complete-record planning evaluation without mutation authorization.

This script does not start unless LOCALPILOT_COMPLETE_RECORD_PLAN_APPROVED=1.
It does not grant desktop mutation, override the model, disable authentication,
write spreadsheet cells, or reveal evaluation answers to the agent.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from localpilot.evaluation import (
    load_evaluation,
    score_extraction,
    score_extraction_values,
    score_plan,
)
from localpilot.extract import extract_extraction, grounding_report, validate_extraction
from localpilot.live_ports import FileApproval, FileLease, FileTeachingSource, SystemClock
from localpilot.numbers_live import LiveRegisterObserver
from localpilot.openclaw_gateway import OpenClawGatewayClient
from localpilot.staged import StagedRegisterController
from localpilot.store import FileTaskStore

TASK_ID = "complete-register-record-plan"


class PlanningExport:
    def export(self):
        raise RuntimeError("Planning evaluation does not export or mutate the workbook.")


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
    if os.environ.get("LOCALPILOT_COMPLETE_RECORD_PLAN_APPROVED") != "1":
        raise SystemExit(
            "Refusing to start. Set LOCALPILOT_COMPLETE_RECORD_PLAN_APPROVED=1 only after operator approval."
        )
    evaluation = load_evaluation(env_path("LOCALPILOT_EVALUATION_PATH"))
    helper = env_path("LOCALPILOT_OBSERVE_HELPER")
    store = FileTaskStore(env_path("LOCALPILOT_TASK_STORE"))
    approval = FileApproval(env_path("LOCALPILOT_APPROVAL_PATH"))
    if not approval.is_granted(TASK_ID):
        raise SystemExit("Approval file does not grant complete-register-record-plan.")
    client = OpenClawGatewayClient(
        cli_prefix=[os.environ["LOCALPILOT_OPENCLAW_NODE"], os.environ["LOCALPILOT_OPENCLAW_ENTRY"]],
        session_key=os.environ["LOCALPILOT_SESSION_KEY"],
        timeout_seconds=int(os.environ.get("LOCALPILOT_TURN_TIMEOUT", "180")),
        thinking="off",
    )
    controller = StagedRegisterController(
        openclaw=client,
        register=LiveRegisterObserver(lambda rows: observe_rows(helper, rows)),
        exporter=PlanningExport(),
        lease=FileLease(env_path("LOCALPILOT_LEASE_PATH")),
        approval=approval,
        clock=SystemClock(),
        store=store,
        evaluation=evaluation,
        source=FileTeachingSource(env_path("LOCALPILOT_TEACHING_PATH")),
        context_limit=16384,
        task_id=TASK_ID,
        plan_only=True,
    )
    if not store.path_for(TASK_ID).exists():
        controller.create()
    record = controller.start()
    source = FileTeachingSource(env_path("LOCALPILOT_TEACHING_PATH"))
    raw = record.raw_extraction
    if raw is None:
        for turn in reversed(record.turns):
            if "{" in (turn.visible_text or "") and record.stage == "extract":
                try:
                    raw = extract_extraction(turn.visible_text)
                except ValueError:
                    raw = None
                break
    returned = record.extraction
    structural = None
    grounding = None
    if returned:
        structural = validate_extraction(
            returned,
            source_text=source.read_teaching(),
            message_identity=source.message_identity(),
        )
        grounding = grounding_report(
            returned,
            source_text=source.read_teaching(),
            message_identity=source.message_identity(),
        )
    identifier = None
    if returned:
        for fact in returned.get("facts") or []:
            if isinstance(fact, dict) and fact.get("field") == "source_email_identifier":
                identifier = fact
                break
    report = {
        "task": record.to_dict(),
        "raw_model_extraction_accuracy": {
            "status_aware": score_extraction(raw or {}, evaluation) if raw else None,
            "value_only": score_extraction_values(raw or {}, evaluation) if raw else None,
        },
        "structural_normalization": {
            "transformations": list(record.extraction_transformations or []),
            "extraction_ok": bool(structural.ok) if structural else False,
            "extraction_reasons": list(structural.reasons) if structural else [],
        },
        "infrastructure_supplied_metadata": identifier,
        "final_assembled_record_accuracy": {
            "status_aware": score_extraction(returned or {}, evaluation) if returned else None,
            "value_only": score_extraction_values(returned or {}, evaluation) if returned else None,
        },
        "structural_validity": {
            "extraction_ok": bool(structural.ok) if structural else False,
            "extraction_reasons": list(structural.reasons) if structural else [],
            "plan_ok": bool(record.plan),
            "extract_repairs": record.extract_repairs,
            "schema_repairs": record.schema_repairs,
            "stage": record.stage,
            "state": record.state.value,
            "block_reason": record.block_reason,
        },
        "source_grounding": grounding,
        "semantics": {
            "extraction": score_extraction(returned or {}, evaluation) if returned else None,
            "plan": score_plan(record.plan or {}, evaluation) if record.plan else None,
        },
    }
    print(json.dumps(report, indent=2, sort_keys=True))
    raise SystemExit(0 if record.stage == "planned" and record.plan else 1)


if __name__ == "__main__":
    main()
