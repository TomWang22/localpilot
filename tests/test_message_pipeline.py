"""Staged one-message pipeline with checkpoints and no answer injection."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from test_record_plan import HEADERS, HELD_OUT_SOURCE, held_out_extraction
from xlsx_fixture import write_xlsx


class FakeModel:
    def __init__(self, replies: list[str]) -> None:
        self.replies = list(replies)
        self.prompts: list[str] = []

    def complete(self, prompt: str, schema: dict | None = None) -> str:
        del schema
        self.prompts.append(prompt)
        if not self.replies:
            raise RuntimeError("No fake model reply remains.")
        return self.replies.pop(0)


class FakeWorkbook:
    def __init__(self) -> None:
        self.headers = {chr(ord("A") + index): header for index, header in enumerate(HEADERS)}
        self.rows = {
            "2": {col: "" for col in self.headers},
            "3": {col: "" for col in self.headers},
            "4": {col: "" for col in self.headers},
        }
        self.rows["2"]["A"] = "Existing Person"
        self.entered: list[tuple[str, str, str]] = []
        self.binding = {"title": "Capability-Register 2", "window_id": "9001", "pid": "4242"}

    def observe_headers(self) -> dict[str, str]:
        return dict(self.headers)

    def observe_occupied_rows(self) -> dict[str, dict[str, str]]:
        occupied = {}
        for row, values in self.rows.items():
            if any(values.values()):
                occupied[row] = dict(values)
        return occupied

    def observe_rows(self) -> dict[str, dict[str, str]]:
        return {row: dict(values) for row, values in self.rows.items()}

    def observe_row(self, table_row: str) -> dict[str, str]:
        return dict(self.rows.get(str(table_row)) or {col: "" for col in self.headers})

    def enter_cell(self, table_row: str, table_col: str, value: str, *, allow_overwrite: bool = False) -> str:
        current = self.rows[str(table_row)][table_col]
        if current and current != value and not allow_overwrite:
            return "outcome: not_started\noccupied\n"
        self.rows[str(table_row)][table_col] = value
        self.entered.append((str(table_row), table_col, value))
        return "outcome: verified_success\ncommitted: yes\n"

    def export(self) -> str:
        return "outcome: verified_success\nexported\n"


class MessagePipelineTests(unittest.TestCase):
    def test_pipeline_processes_one_message_and_writes_a_checkpoint(self) -> None:
        from localpilot.message_pipeline import MessagePipeline

        tmp = Path(tempfile.mkdtemp())
        extraction = held_out_extraction()
        model_facts = {
            "skill": "onboarding-register",
            "source": "sources/TASK-009.txt",
            "facts": [item for item in extraction["facts"] if item["field"] != "source_email_identifier"],
        }
        semantic = {
            "skill": "onboarding-register",
            "source": "sources/TASK-009.txt",
            "operation": "insert",
            "fields": {
                "name": "Jordan Hale",
                "employee ID": "NH-1001",
                "job title": "Analyst",
                "department": "Support",
                "employment type": "contractor",
                "start date": "2027-03-04",
                "hourly rate": "18.50",
                "compensation basis": "hourly",
                "currency": "CAD",
                "pay frequency": "weekly",
                "manager": "Priya Shah",
                "location": "Ottawa",
            },
        }
        model = FakeModel([json.dumps(model_facts), json.dumps(semantic)])
        workbook = FakeWorkbook()
        pipeline = MessagePipeline(
            model=model,
            workbook=workbook,
            skill_text="Extract only stated facts. Do not invent values.",
            checkpoint_dir=tmp,
        )
        result = pipeline.process_message(
            identity="TASK-009",
            source_name="sources/TASK-009.txt",
            source_text=HELD_OUT_SOURCE,
        )
        self.assertTrue(result.ok, result.reasons)
        self.assertEqual(result.operation, "insert")
        self.assertTrue((tmp / "TASK-009.json").is_file())
        self.assertTrue(any(item[0] == "3" for item in workbook.entered))
        self.assertEqual(workbook.rows["3"]["A"], "Jordan Hale")
        self.assertEqual(workbook.rows["2"]["A"], "Existing Person")
        blob = "\n".join(model.prompts)
        self.assertIn("TASK-009", blob)
        self.assertNotIn("table_row", blob)
        self.assertNotIn("expected-after-eval", blob)
        self.assertNotIn("NH-2201", blob)

    def test_completed_records_remain_when_the_next_message_is_skipped(self) -> None:
        from localpilot.message_pipeline import MessagePipeline

        tmp = Path(tempfile.mkdtemp())
        extraction = held_out_extraction()
        model_facts = {
            "skill": "onboarding-register",
            "source": "sources/TASK-009.txt",
            "facts": [item for item in extraction["facts"] if item["field"] != "source_email_identifier"],
        }
        skip_extraction = {
            "skill": "onboarding-register",
            "source": "sources/TASK-010.txt",
            "facts": [
                {
                    "field": item["field"],
                    "status": "missing",
                    "value": "",
                    "evidence": "",
                }
                for item in extraction["facts"]
                if item["field"] != "source_email_identifier"
            ],
        }
        insert_plan = {
            "skill": "onboarding-register",
            "source": "sources/TASK-009.txt",
            "operation": "insert",
            "fields": {
                "name": "Jordan Hale",
                "employee ID": "NH-1001",
                "job title": "Analyst",
                "department": "Support",
                "employment type": "contractor",
                "start date": "2027-03-04",
                "hourly rate": "18.50",
                "compensation basis": "hourly",
                "currency": "CAD",
                "pay frequency": "weekly",
                "manager": "Priya Shah",
                "location": "Ottawa",
            },
        }
        skip_plan = {
            "skill": "onboarding-register",
            "source": "sources/TASK-010.txt",
            "operation": "skip",
            "fields": {},
        }
        model = FakeModel(
            [
                json.dumps(model_facts),
                json.dumps(insert_plan),
                json.dumps(skip_extraction),
                json.dumps(skip_plan),
            ]
        )
        workbook = FakeWorkbook()
        pipeline = MessagePipeline(
            model=model,
            workbook=workbook,
            skill_text="Extract only stated facts. Do not invent values.",
            checkpoint_dir=tmp,
        )
        first = pipeline.process_message(
            identity="TASK-009",
            source_name="sources/TASK-009.txt",
            source_text=HELD_OUT_SOURCE,
        )
        second = pipeline.process_message(
            identity="TASK-010",
            source_name="sources/TASK-010.txt",
            source_text="Identifier: TASK-010\nNo employee record is attached.\n",
        )
        self.assertTrue(first.ok, first.reasons)
        self.assertTrue(second.ok, second.reasons)
        self.assertEqual(workbook.rows["3"]["A"], "Jordan Hale")
        self.assertEqual(second.operation, "skip")

    def test_pipeline_prompts_do_not_include_held_out_answers(self) -> None:
        from localpilot.message_pipeline import extraction_prompt, plan_prompt

        blob = extraction_prompt(
            skill_text="skill",
            source_name="sources/TASK-009.txt",
            source_text=HELD_OUT_SOURCE,
        ) + plan_prompt(
            skill_text="skill",
            source_name="sources/TASK-009.txt",
            extraction=held_out_extraction(),
            headers={chr(ord("A") + index): header for index, header in enumerate(HEADERS)},
            occupied_rows={"2": {"A": "Existing Person"}},
            window="Capability-Register 2",
        )
        for secret in ("NH-2201", "Amira Cole", "expected-after-eval", "74,500"):
            self.assertNotIn(secret, blob)
        self.assertNotIn("Choose the table row", blob)

    def test_incomplete_headers_are_refused_before_planning(self) -> None:
        from localpilot.message_pipeline import MessagePipeline

        tmp = Path(tempfile.mkdtemp())
        extraction = held_out_extraction()
        model_facts = {
            "skill": "onboarding-register",
            "source": "sources/TASK-009.txt",
            "facts": [item for item in extraction["facts"] if item["field"] != "source_email_identifier"],
        }
        model = FakeModel([json.dumps(model_facts)])
        workbook = FakeWorkbook()
        workbook.headers["Q"] = ""
        pipeline = MessagePipeline(
            model=model,
            workbook=workbook,
            skill_text="Extract only stated facts. Do not invent values.",
            checkpoint_dir=tmp,
        )
        result = pipeline.process_message(
            identity="TASK-009",
            source_name="sources/TASK-009.txt",
            source_text=HELD_OUT_SOURCE,
        )
        self.assertFalse(result.ok)
        self.assertTrue(any("header" in reason.lower() for reason in result.reasons))
        self.assertEqual(workbook.entered, [])


if __name__ == "__main__":
    unittest.main()
