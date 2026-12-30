"""Evaluation tool surface isolation and generic capability tools."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from evaluation_mcp import LiveDesktop
from localpilot.evaluation_surface import EvaluationSurface
from test_document_lifecycle import FakeDesktop
from xlsx_fixture import write_xlsx

UPSTREAM = ROOT.parent / "localpilot-upstream"
HELDOUT_ANSWERS = UPSTREAM / "heldout-eval-answers"


class EvaluationSurfaceTests(unittest.TestCase):
    def setUp(self) -> None:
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

    def test_observe_uses_table_scope_without_model_supplied_selector(self) -> None:
        opened = self.surface.handle(
            "document_open",
            {"path": "documents/Capability-Register.xlsx"},
        )
        self.assertIn("outcome: verified_success", opened)
        reply = self.surface.handle(
            "document_observe",
            {"rows": "1", "within": "A1:F6"},
        )
        self.assertIn("outcome: verified_success", reply)
        observe_calls = [args for name, args in self.desktop.calls if name == "observe"]
        self.assertEqual(observe_calls[-1]["within"], "AXTable")
        self.assertEqual(observe_calls[-1]["rows"], "1")
        self.assertIn('AXCell "item" table_row=1 table_col=A', reply)

    def test_enter_cell_does_not_require_a_separate_authorize_call(self) -> None:
        opened = self.surface.handle(
            "document_open",
            {"path": "documents/Capability-Register.xlsx"},
        )
        self.assertIn("outcome: verified_success", opened)
        reply = self.surface.handle(
            "enter_cell",
            {"table_row": "2", "table_col": "B", "value": "4"},
        )
        self.assertIn("outcome: verified_success", reply)
        self.assertEqual(self.desktop.committed_b, "4")

    def test_surface_opens_authorized_workbook_from_closed_state(self) -> None:
        reply = self.surface.handle(
            "document_open",
            {"path": "documents/Capability-Register.xlsx"},
        )
        self.assertIn("outcome: verified_success", reply)
        self.assertIn("Capability-Register", reply)
        self.assertEqual(self.desktop.opened[-1].endswith("Capability-Register.xlsx"), True)

    def test_open_after_launch_reports_dispatched_unverified_when_bind_fails(self) -> None:
        self.desktop.window_title = "New-Hire-Onboarding-Register-WORKING"
        reply = self.surface.handle(
            "document_open",
            {"path": "documents/Capability-Register.xlsx"},
        )
        self.assertTrue(self.desktop.opened)
        self.assertIn("outcome: dispatched_unverified", reply)
        self.assertNotIn("outcome: not_started", reply)
        self.assertIn("No matching application window was found after open.", reply)

    def test_window_enumeration_failure_is_not_reported_as_missing_window(self) -> None:
        self.desktop.list_error = "Window enumeration failed: assistive access denied."
        reply = self.surface.handle(
            "document_open",
            {"path": "documents/Capability-Register.xlsx"},
        )
        self.assertTrue(self.desktop.opened)
        self.assertIn("outcome: dispatched_unverified", reply)
        self.assertIn("assistive access denied", reply)
        self.assertNotIn("outcome: not_started", reply)

    def test_unauthorized_open_remains_pre_dispatch_refusal(self) -> None:
        reply = self.surface.handle(
            "document_open",
            {"path": str(ROOT / "README.md")},
        )
        self.assertEqual(self.desktop.opened, [])
        self.assertIn("outcome: not_started", reply)

    def test_live_open_wait_enumeration_failure_is_dispatched_unverified(self) -> None:
        class FakeAdapter:
            def handle(self, name: str, arguments: dict) -> str:
                return "outcome: not_started\nCapability manifest idle timeout exceeded.\n"

        def runner(argv: list[str]) -> tuple[int, str, str]:
            return 0, "", ""

        desktop = LiveDesktop(FakeAdapter(), "Numbers", runner=runner)
        surface = EvaluationSurface.from_config(
            {
                "allow_roots": [str(self.tmp / "authorized"), str(self.tmp / "working")],
                "deny_roots": [
                    str(self.tmp / "answers"),
                    str(ROOT / "docs" / "research"),
                    str(ROOT),
                    str(HELDOUT_ANSWERS),
                ],
                "deny_names": ["expected.json", "expected-after-eval.json"],
                "app": "Numbers",
                "approved_documents": [str(self.tmp / "authorized" / "documents" / "Capability-Register.xlsx")],
                "working_path": str(self.tmp / "working" / "Capability-Register-WORKING.xlsx"),
                "original_path": str(self.tmp / "authorized" / "documents" / "Capability-Register.xlsx"),
            },
            desktop=desktop,
        )
        reply = surface.handle(
            "document_open",
            {"path": "documents/Capability-Register.xlsx"},
        )
        self.assertEqual(desktop.last_open["returncode"], 0)
        self.assertTrue(reply.startswith("outcome: dispatched_unverified\n"))
        self.assertIn("idle timeout", reply)
        self.assertNotIn("outcome: not_started", reply)
