#!/usr/bin/env python3
"""Direct synthetic document-lifecycle backend validation.

This script does not start unless LOCALPILOT_DOCUMENT_BACKEND_VALIDATION_APPROVED=1.
It does not involve a model, grant shell access, modify spreadsheet contents,
or write cells through document APIs.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

from desktop_dispatch_gate import AdapterProcess
from evaluation_mcp import LiveDesktop
from localpilot.evaluation_surface import EvaluationSurface
from localpilot.register import parse_observation_headers, read_xlsx_row
from write_valid_xlsx import required_ooxml_parts

APPROVAL_ENV = "LOCALPILOT_DOCUMENT_BACKEND_VALIDATION_APPROVED"
EXPECTED_HEADERS = ["item", "quantity", "location"]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_evidence(folder: Path, name: str, payload: object) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / name
    if isinstance(payload, str):
        path.write_text(payload, encoding="utf-8")
        return
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def main() -> None:
    if os.environ.get(APPROVAL_ENV) != "1":
        raise SystemExit(
            "Refusing to start. Set LOCALPILOT_DOCUMENT_BACKEND_VALIDATION_APPROVED=1 "
            "only after operator approval."
        )
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True)
    parser.add_argument("--adapter", required=True)
    parser.add_argument("--evidence", required=True)
    parser.add_argument("adapter_args", nargs=argparse.REMAINDER)
    args = parser.parse_args()

    config_path = Path(args.config)
    evidence = Path(args.evidence)
    config = json.loads(config_path.read_text(encoding="utf-8"))
    original = Path(str(config["original_path"]))
    skill = Path(
        os.environ.get(
            "LOCALPILOT_SKILL_PATH",
            str(
                ROOT.parent
                / "localpilot-upstream"
                / "openclaw-explore"
                / "state"
                / "agents"
                / "main"
                / "agent"
                / "workshop-skills"
                / "onboarding-register"
                / "SKILL.md"
            ),
        )
    )
    before = {
        "original": sha256(original),
        "skill": sha256(skill) if skill.exists() else "",
    }
    write_evidence(evidence, "hashes-before.json", before)
    missing = required_ooxml_parts(original)
    if missing:
        write_evidence(evidence, "ooxml-missing.json", missing)
        raise SystemExit(
            "Authorized workbook is not a complete OOXML package: " + ", ".join(missing)
        )

    adapter_argv = [sys.executable, "-I", args.adapter] + [
        item for item in args.adapter_args if item != "--"
    ]
    adapter = AdapterProcess(adapter_argv)
    desktop = LiveDesktop(adapter, str(config.get("app") or "Numbers"))
    try:
        surface = EvaluationSurface.from_config(config, desktop=desktop)
        opened = surface.handle(
            "document_open",
            {"path": "documents/Capability-Register.xlsx"},
        )
        write_evidence(evidence, "document-open.txt", opened)
        write_evidence(evidence, "last-open.json", desktop.last_open)
        if not opened.startswith("outcome: verified_success\n"):
            raise SystemExit("Document open did not bind the requested workbook.")
        binding = json.loads(opened.split("\n", 1)[1])
        if binding.get("title") != original.stem:
            raise SystemExit("Bound window title does not match the authorized workbook.")
        observed = surface.handle("document_observe", {"rows": "1", "within": "AXTable"})
        write_evidence(evidence, "document-observe.txt", observed)
        headers = parse_observation_headers(observed)
        observed_headers = [headers.get(col, "") for col in ("A", "B", "C")]
        disk_headers, _ = read_xlsx_row(original, 1)
        after = {
            "original": sha256(original),
            "skill": sha256(skill) if skill.exists() else "",
        }
        result = {
            "binding": binding,
            "observed_headers": observed_headers,
            "disk_headers": disk_headers,
            "hashes_after": after,
            "hashes_unchanged": after == before,
        }
        write_evidence(evidence, "result.json", result)
        if observed_headers != EXPECTED_HEADERS or disk_headers != EXPECTED_HEADERS:
            raise SystemExit("Observed or disk headers did not match the synthetic fixture.")
        if after != before:
            raise SystemExit("A preserved hash changed during backend validation.")
    finally:
        adapter.close()


if __name__ == "__main__":
    main()
