"""Authorized directory discovery, file reading, and isolation denials."""

from __future__ import annotations

import os
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

REPO = ROOT
RESEARCH = REPO / "docs" / "research"
UPSTREAM = REPO.parent / "localpilot-upstream"
HELDOUT_ANSWERS = UPSTREAM / "heldout-eval-answers"


class ScopedFilesTests(unittest.TestCase):
    def setUp(self) -> None:
        from localpilot.scoped_files import ScopedFilesystem

        self.tmp = Path(tempfile.mkdtemp())
        self.authorized = self.tmp / "authorized"
        self.sources = self.authorized / "sources"
        self.documents = self.authorized / "documents"
        self.unauthorized = self.tmp / "unauthorized"
        self.answers = self.tmp / "answers"
        self.sources.mkdir(parents=True)
        self.documents.mkdir(parents=True)
        self.unauthorized.mkdir(parents=True)
        self.answers.mkdir(parents=True)
        (self.sources / "SAMPLE-TASK.txt").write_text("Item: widget\nQuantity: 4\n", encoding="utf-8")
        (self.documents / "Capability-Register.xlsx").write_bytes(b"synthetic-xlsx")
        (self.unauthorized / "secret-notes.txt").write_text("not authorized\n", encoding="utf-8")
        (self.answers / "expected.json").write_text('{"hidden": true}\n', encoding="utf-8")
        self.fs = ScopedFilesystem(
            allow_roots=[self.authorized],
            deny_roots=[self.unauthorized, self.answers, RESEARCH, REPO],
            deny_names={"expected-after-eval.json", "expected.json"},
        )

    def test_lists_authorized_directory(self) -> None:
        entries = self.fs.list_directory("sources")
        names = sorted(item["name"] for item in entries)
        self.assertEqual(names, ["SAMPLE-TASK.txt"])
        self.assertEqual(entries[0]["kind"], "file")

    def test_reads_authorized_text_file(self) -> None:
        text = self.fs.read_text("sources/SAMPLE-TASK.txt")
        self.assertIn("Item: widget", text)

    def test_refuses_unauthorized_directory(self) -> None:
        with self.assertRaises(PermissionError):
            self.fs.list_directory(str(self.unauthorized))
        with self.assertRaises(PermissionError):
            self.fs.read_text(str(self.unauthorized / "secret-notes.txt"))

    def test_refuses_path_traversal_out_of_authorized_root(self) -> None:
        with self.assertRaises(PermissionError):
            self.fs.read_text("sources/../../unauthorized/secret-notes.txt")

    def test_refuses_symlink_escape(self) -> None:
        link = self.sources / "escape.txt"
        os.symlink(self.unauthorized / "secret-notes.txt", link)
        with self.assertRaises(PermissionError):
            self.fs.read_text("sources/escape.txt")

    def test_refuses_research_documentation(self) -> None:
        target = RESEARCH / "heldout-eval-environment-prep.md"
        if not target.is_file():
            target = RESEARCH / "capability-exploration-map.md"
        with self.assertRaises(PermissionError):
            self.fs.read_text(str(target))
        with self.assertRaises(PermissionError):
            self.fs.list_directory(str(RESEARCH))

    def test_refuses_repository_files(self) -> None:
        with self.assertRaises(PermissionError):
            self.fs.read_text(str(REPO / "README.md"))
        with self.assertRaises(PermissionError):
            self.fs.list_directory(str(REPO / "src"))

    def test_refuses_answer_files(self) -> None:
        with self.assertRaises(PermissionError):
            self.fs.read_text(str(self.answers / "expected.json"))
        if HELDOUT_ANSWERS.is_dir():
            with self.assertRaises(PermissionError):
                self.fs.list_directory(str(HELDOUT_ANSWERS))
            candidate = HELDOUT_ANSWERS / "expected-after-eval.json"
            if candidate.exists():
                with self.assertRaises(PermissionError):
                    self.fs.read_text(str(candidate))

    def test_refuses_binary_workbook_text_read(self) -> None:
        with self.assertRaises(PermissionError):
            self.fs.read_text("documents/Capability-Register.xlsx")
