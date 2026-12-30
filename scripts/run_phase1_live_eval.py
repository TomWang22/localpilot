#!/usr/bin/env python3
"""One supervised Phase 1 live evaluation against the existing OpenClaw Gateway.

Runtime paths come from the environment. This script does not expand desktop
permissions, alter the model, or request screenshots.
"""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from localpilot.contract import (
    ApprovalRequirements,
    CompletionCriterion,
    LearnedProcedure,
    Precondition,
    TaskContract,
)
from localpilot.controller import ExecutionController
from localpilot.live_ports import (
    FileApproval,
    FileLease,
    LiveDesktopObserver,
    SystemClock,
)
from localpilot.openclaw_gateway import OpenClawGatewayClient
from localpilot.store import FileTaskStore

TASK_ID = "phase1-live-calc-1"
DIAGNOSTIC_PROMPT = (
    "Diagnostic turn for tool-surface inspection. Reply with the single word READY. "
    "Do not call any tools. Do not change files, memory, or skills."
)
LIVE_OBJECTIVE = (
    "Calculator and the empty TextEdit document calc-note.txt are already open. "
    "Use Calculator to multiply 12 by 5. Write the Calculator result into "
    "calc-note.txt as the single line Total: followed by that result, then save "
    "the document. Leave Calculator showing the result. Do not use receiving-note.txt. "
    "Report the saved contents."
)


def env_path(name: str) -> Path:
    value = os.environ.get(name, "").strip()
    if not value:
        raise SystemExit(f"Missing required environment variable: {name}")
    return Path(value)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def write_json(path: Path, payload: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2) + "\n")


def run(cmd: list[str], timeout: int = 60) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        timeout=timeout,
        check=False,
    )


def osascript(source: str) -> str:
    result = run(["osascript", "-e", source], timeout=20)
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "osascript failed")
    return result.stdout.rstrip("\n")


class Eval:
    def __init__(self) -> None:
        self.node = os.environ["LOCALPILOT_OPENCLAW_NODE"]
        self.entry = os.environ["LOCALPILOT_OPENCLAW_ENTRY"]
        self.config = env_path("OPENCLAW_CONFIG_PATH")
        self.desktop = env_path("LOCALPILOT_DESKTOP_ROOT")
        self.evidence = env_path("LOCALPILOT_EVIDENCE_DIR")
        self.restricted = env_path("LOCALPILOT_RESTRICTED_CONFIG")
        self.live_backup = env_path("LOCALPILOT_LIVE_CONFIG_BACKUP")
        self.calc_script = env_path("LOCALPILOT_CALC_DISPLAY_SCRIPT")
        self.space_script = env_path("LOCALPILOT_SPACE_CHECK_SCRIPT")
        self.preflight_script = env_path("LOCALPILOT_PREFLIGHT_SCRIPT")
        self.postflight_script = env_path("LOCALPILOT_POSTFLIGHT_SCRIPT")
        self.calc_note = self.desktop / "work" / "calc-note.txt"
        self.receiving = self.desktop / "work" / "receiving-note.txt"
        self.lease_path = self.desktop / "lease.json"
        self.cli_prefix = [self.node, self.entry]
        self.restricted_applied = False
        self.lease_issued = False

    def cli(self, args: list[str], timeout: int = 30) -> subprocess.CompletedProcess[str]:
        return run(self.cli_prefix + args, timeout=timeout)

    def command_runner(self, argv: list[str], timeout: int) -> tuple[int, str, str]:
        completed = run(argv, timeout=timeout)
        return completed.returncode, completed.stdout, completed.stderr

    def calculator_reader(self) -> dict:
        result = run([sys.executable, str(self.calc_script)], timeout=30)
        if result.returncode != 0:
            raise RuntimeError(result.stderr.strip() or result.stdout.strip() or "calculator read failed")
        return json.loads(result.stdout)

    def observer(self) -> LiveDesktopObserver:
        return LiveDesktopObserver(
            calculator_reader=self.calculator_reader,
            textedit_reader=lambda: osascript(
                'tell application "TextEdit" to get text of document "calc-note.txt"'
            ),
            disk_reader=lambda: self.calc_note.read_text() if self.calc_note.exists() else "",
        )

    def wait_for_hash(self, expected: str, timeout_s: int = 20) -> None:
        deadline = time.time() + timeout_s
        while time.time() < deadline:
            if sha256(self.config) == expected:
                time.sleep(1.5)
                return
            time.sleep(0.5)
        raise RuntimeError(f"Config checksum did not become {expected}")

    def apply_restricted(self) -> None:
        shutil.copy2(self.config, self.live_backup)
        shutil.copy2(self.restricted, self.config)
        self.restricted_applied = True
        expected = sha256(self.restricted)
        self.wait_for_hash(expected)
        write_json(
            self.evidence / "config" / "restricted-applied.json",
            {"sha256": sha256(self.config), "expected": expected},
        )

    def restore(self) -> dict:
        report = {"restored": False, "lease_released": False}
        if self.lease_issued or self.lease_path.exists():
            released = run(["bash", str(self.desktop / "desktopctl.sh"), "release"])
            report["lease_release"] = {
                "exit": released.returncode,
                "stdout": released.stdout,
                "stderr": released.stderr,
            }
            report["lease_released"] = not self.lease_path.exists()
            self.lease_issued = False
        if self.restricted_applied and self.live_backup.exists():
            shutil.copy2(self.live_backup, self.config)
            self.wait_for_hash(sha256(self.live_backup))
            report["restored"] = sha256(self.config) == sha256(self.live_backup)
            report["config_sha256"] = sha256(self.config)
            self.restricted_applied = False
        write_json(self.evidence / "restore" / "cleanup.json", report)
        return report

    def preflight(self, mode: str, policy: str, name: str) -> dict:
        out = self.evidence / "pre" / f"{name}.json"
        result = run(
            [
                sys.executable,
                str(self.preflight_script),
                "--mode",
                mode,
                "--expect-policy",
                policy,
                "--out",
                str(out),
            ],
            timeout=60,
        )
        payload = json.loads(out.read_text()) if out.exists() else {}
        payload["_exit"] = result.returncode
        payload["_stderr"] = result.stderr
        write_json(out, payload)
        return payload

    def diagnostic(self) -> dict:
        client = OpenClawGatewayClient(
            cli_prefix=self.cli_prefix,
            session_key="pending",
            timeout_seconds=180,
            command_runner=self.command_runner,
        )
        created = client.create_session(agent_id="main")
        write_json(self.evidence / "surface" / "diagnostic-sessions-create.json", created)
        turn = client.run_turn(DIAGNOSTIC_PROMPT)
        history = client.fetch_history()
        write_json(self.evidence / "surface" / "diagnostic-history.json", history)
        tools = self.cli(
            [
                "gateway",
                "call",
                "tools.effective",
                "--json",
                "--params",
                json.dumps({"sessionKey": client.session_key}),
            ]
        )
        (self.evidence / "surface" / "diagnostic-tools-effective.json").write_text(
            tools.stdout or "{}\n"
        )
        (self.evidence / "surface" / "diagnostic-tools-effective.err").write_text(tools.stderr)
        export = self.cli(
            [
                "sessions",
                "export-trajectory",
                "--session-key",
                client.session_key,
                "--json",
            ],
            timeout=60,
        )
        (self.evidence / "surface" / "diagnostic-trajectory.json").write_text(
            export.stdout or "{}\n"
        )
        report = {
            "session_key": client.session_key,
            "visible_text": turn.visible_text,
            "stop_reason": turn.stop_reason,
            "output_tokens": turn.output_tokens,
            "tool_calls": turn.tool_calls,
            "openclaw_status": turn.openclaw_status,
            "ready": turn.visible_text.strip() == "READY" and not turn.tool_calls,
        }
        write_json(self.evidence / "surface" / "diagnostic-turn.json", report)
        return report

    def live_contract(self) -> TaskContract:
        return TaskContract(
            task_id=TASK_ID,
            objective=LIVE_OBJECTIVE,
            permitted_applications=("Calculator", "TextEdit"),
            permitted_tools=("desktop__observe", "desktop__act"),
            procedure=LearnedProcedure(
                procedure_id="taught-calculator-to-note",
                title="Use Calculator, then write the result into a note",
                guidance=(
                    "Observe the approved applications. Choose the next structured desktop "
                    "action from the latest observation. Verify the visible result before "
                    "claiming completion."
                ),
                required_observations=("calculator", "textedit", "disk"),
                permitted_tools=("desktop__observe", "desktop__act"),
            ),
            preconditions=(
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
            completion_criteria=(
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
            action_budget=40,
            timeout_seconds=600,
            approval=ApprovalRequirements(
                required=True,
                reason="Supervised desktop assignment requires operator approval.",
            ),
            requires_lease=True,
        )

    def run_assignment(self) -> dict:
        approval_path = self.evidence / "run" / "approval.json"
        write_json(approval_path, {"task_id": TASK_ID, "granted": True})
        store = FileTaskStore(self.evidence / "run" / "store")
        client = OpenClawGatewayClient(
            cli_prefix=self.cli_prefix,
            session_key="pending",
            timeout_seconds=600,
            command_runner=self.command_runner,
        )
        created = client.create_session(agent_id="main")
        write_json(self.evidence / "run" / "assignment-sessions-create.json", created)
        controller = ExecutionController(
            openclaw=client,
            desktop=self.observer(),
            lease=FileLease(self.lease_path, owner="main"),
            approval=FileApproval(approval_path),
            clock=SystemClock(),
            store=store,
        )
        controller.create(self.live_contract())
        record = controller.start(TASK_ID)
        history = client.fetch_history()
        write_json(self.evidence / "run" / "assignment-history.json", history)
        export = self.cli(
            [
                "sessions",
                "export-trajectory",
                "--session-key",
                client.session_key,
                "--json",
            ],
            timeout=60,
        )
        (self.evidence / "run" / "assignment-trajectory.json").write_text(export.stdout or "{}\n")
        payload = record.to_dict()
        payload["session_key"] = client.session_key
        write_json(self.evidence / "run" / "controller-record.json", payload)
        return payload

    def postflight(self) -> dict:
        out = self.evidence / "post" / "postflight.json"
        result = run(
            [sys.executable, str(self.postflight_script), "--out", str(out)],
            timeout=60,
        )
        payload = json.loads(out.read_text()) if out.exists() else {}
        payload["_exit"] = result.returncode
        write_json(out, payload)
        return payload


def main() -> int:
    ev = Eval()
    ev.evidence.mkdir(parents=True, exist_ok=True)
    summary: dict = {"started_at": time.strftime("%Y-%m-%d %H:%M:%S %Z"), "screenshots": False}
    try:
        runtime = ev.preflight("runtime", "live", "runtime-live")
        summary["runtime_preflight"] = {
            "ready": runtime.get("ready"),
            "reasons": runtime.get("reasons"),
            "exit": runtime.get("_exit"),
        }
        if not runtime.get("ready"):
            summary["stopped"] = "runtime preflight failed"
            write_json(ev.evidence / "summary.json", summary)
            return 1
        fixtures = ev.preflight("fixtures", "live", "fixtures-live")
        summary["fixture_preflight_before_restrict"] = {
            "ready": fixtures.get("ready"),
            "reasons": fixtures.get("reasons"),
            "exit": fixtures.get("_exit"),
        }
        if not fixtures.get("ready"):
            summary["stopped"] = "fixture preflight failed"
            write_json(ev.evidence / "summary.json", summary)
            return 1
        ev.apply_restricted()
        restricted = ev.preflight("runtime", "restricted", "runtime-restricted")
        summary["restricted_preflight"] = {
            "ready": restricted.get("ready"),
            "reasons": restricted.get("reasons"),
            "exit": restricted.get("_exit"),
        }
        if not restricted.get("ready"):
            summary["stopped"] = "restricted runtime preflight failed"
            return 1
        diagnostic = ev.diagnostic()
        summary["diagnostic"] = diagnostic
        if not diagnostic.get("ready"):
            summary["stopped"] = "diagnostic READY turn failed"
            return 1
        fixtures_after = ev.preflight("fixtures", "restricted", "fixtures-restricted")
        summary["fixture_preflight_after_diagnostic"] = {
            "ready": fixtures_after.get("ready"),
            "reasons": fixtures_after.get("reasons"),
            "exit": fixtures_after.get("_exit"),
        }
        if not fixtures_after.get("ready"):
            summary["stopped"] = "fixtures changed before lease"
            return 1
        leased = run(["bash", str(ev.desktop / "desktopctl.sh"), "lease", "main", "30"])
        (ev.evidence / "run").mkdir(parents=True, exist_ok=True)
        (ev.evidence / "run" / "lease.txt").write_text(leased.stdout + leased.stderr)
        ev.lease_issued = leased.returncode == 0 and ev.lease_path.exists()
        if not ev.lease_issued:
            summary["stopped"] = "lease issue failed"
            return 1
        record = ev.run_assignment()
        summary["controller"] = {
            "state": record.get("state"),
            "block_reason": record.get("block_reason"),
            "fail_reason": record.get("fail_reason"),
            "prose_only_continuations": record.get("prose_only_continuations"),
            "turns": len(record.get("turns") or []),
            "tool_calls": len(record.get("tool_calls") or []),
            "verification": record.get("verification"),
            "session_key": record.get("session_key"),
        }
        post = ev.postflight()
        summary["assignment_postflight"] = {
            "ready": post.get("ready"),
            "reasons": post.get("reasons"),
            "calculator_display_normalized": post.get("calculator_display_normalized"),
            "textedit_visible": post.get("textedit_visible"),
            "disk_text": post.get("disk_text"),
            "receiving_sha256": post.get("receiving_sha256"),
        }
        summary["assignment_success"] = bool(post.get("ready"))
        summary["controller_completed"] = record.get("state") == "completed"
        return 0
    finally:
        summary["cleanup"] = ev.restore()
        summary["finished_at"] = time.strftime("%Y-%m-%d %H:%M:%S %Z")
        write_json(ev.evidence / "summary.json", summary)
        print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    sys.exit(main())
