"""Evaluation tool surface isolation and generic capability tools."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from test_document_lifecycle import FakeDesktop
from xlsx_fixture import write_xlsx

UPSTREAM = ROOT.parent / "localpilot-upstream"
HELDOUT_ANSWERS = UPSTREAM / "heldout-eval-answers"


class EvaluationSurfaceTests(unittest.TestCase):
    def setUp(self) -> None:
        from localpilot.evaluation_surface import EvaluationSurface

        self.tmp = Path(tempfile.mkdtemp())
        authorized = self.tmp / "authorized"
        sources = authorized / "sources"
        documents = authorized / "documents"
        working = self.tmp / "working"
        answers = self.tmp / "answers"
        sources.mkdir(parents=True)
        documents.mkdir(parents=True)
        working.mkdir(parents=True)
        answers.mkdir(parents=True)
        (sources / "SAMPLE-TASK.txt").write_text("item=widget\n", encoding="utf-8")
        original = documents / "Capability-Register.xlsx"
        write_xlsx(original, [["item", "quantity", "location"], ["", "", ""]])
        (answers / "expected.json").write_text("{}\n", encoding="utf-8")
        self.desktop = FakeDesktop()
        self.surface = EvaluationSurface.from_config(
            {
                "allow_roots": [str(authorized), str(working)],
                "deny_roots": [
                    str(answers),
                    str(ROOT / "docs" / "research"),
                    str(ROOT),
                    str(HELDOUT_ANSWERS),
                ],
                "deny_names": ["expected.json", "expected-after-eval.json"],
                "app": "Numbers",
                "approved_documents": [str(original)],
                "working_path": str(working / "Capability-Register-WORKING.xlsx"),
                "original_path": str(original),
            },
            desktop=self.desktop,
        )

    def test_surface_lists_and_reads_authorized_sources(self) -> None:
        listed = self.surface.handle("files_list", {"path": "sources"})
        self.assertIn("SAMPLE-TASK.txt", listed)
        self.assertIn("outcome: verified_success", listed)
        read = self.surface.handle("files_read", {"path": "sources/SAMPLE-TASK.txt"})
        self.assertIn("item=widget", read)

    def test_surface_refuses_research_docs_repo_files_and_answers(self) -> None:
        denied = [
            str(ROOT / "docs" / "research"),
            str(ROOT / "README.md"),
            str(self.tmp / "answers" / "expected.json"),
        ]
        if HELDOUT_ANSWERS.exists():
            denied.append(str(HELDOUT_ANSWERS / "expected-after-eval.json"))
        for path in denied:
            reply = self.surface.handle("files_read", {"path": path})
            self.assertIn("outcome: not_started", reply)
            self.assertNotIn("New-Hire", reply)
            listed = self.surface.handle("files_list", {"path": path})
            self.assertIn("outcome: not_started", listed)

    def test_surface_opens_authorized_workbook_from_closed_state(self) -> None:
        reply = self.surface.handle(
            "document_open",
            {"path": "documents/Capability-Register.xlsx"},
        )
        self.assertIn("outcome: verified_success", reply)
        self.assertIn("Capability-Register", reply)
        self.assertEqual(self.desktop.opened[-1].endswith("Capability-Register.xlsx"), True)
