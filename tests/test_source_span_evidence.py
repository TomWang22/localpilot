"""Source-line and source-span evidence references remain grounded."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from test_record_plan import HELD_OUT_PATH, HELD_OUT_SOURCE, held_out_extraction


class SourceSpanEvidenceTests(unittest.TestCase):
    def test_line_reference_resolves_to_actual_source_text(self) -> None:
        from localpilot.extract import resolve_evidence_reference, value_supported_by_source

        resolved = resolve_evidence_reference("L2", HELD_OUT_SOURCE)
        self.assertIn("NH-1001", resolved)
        self.assertTrue(value_supported_by_source("employee_id", "NH-1001", "L2", HELD_OUT_SOURCE))

    def test_span_reference_supports_a_date_split_across_lines(self) -> None:
        from localpilot.extract import resolve_evidence_reference, value_supported_by_source

        resolved = resolve_evidence_reference("L2-L3", HELD_OUT_SOURCE)
        self.assertIn("4 Mar 2027", resolved)
        self.assertTrue(value_supported_by_source("start_date", "2027-03-04", "lines 2-3", HELD_OUT_SOURCE))

    def test_line_reference_that_does_not_support_the_value_is_rejected(self) -> None:
        from localpilot.extract import assemble_extraction

        payload = held_out_extraction()
        payload["facts"] = [item for item in payload["facts"] if item["field"] != "source_email_identifier"]
        for fact in payload["facts"]:
            if fact["field"] == "employee_id":
                fact["value"] = "NH-1001"
                fact["evidence"] = "L4"
        result = assemble_extraction(
            payload,
            source_text=HELD_OUT_SOURCE,
            message_identity="TASK-009",
            expected_source=HELD_OUT_PATH,
            require_value_grounding=True,
        )
        self.assertFalse(result.ok)
        self.assertTrue(any("employee_id" in reason for reason in result.reasons))

    def test_fabricated_value_is_rejected_even_with_a_real_line_reference(self) -> None:
        from localpilot.extract import assemble_extraction

        payload = held_out_extraction()
        payload["facts"] = [item for item in payload["facts"] if item["field"] != "source_email_identifier"]
        for fact in payload["facts"]:
            if fact["field"] == "hourly_rate":
                fact["value"] = "31.00"
                fact["evidence"] = "L3"
        result = assemble_extraction(
            payload,
            source_text=HELD_OUT_SOURCE,
            message_identity="TASK-009",
            expected_source=HELD_OUT_PATH,
            require_value_grounding=True,
        )
        self.assertFalse(result.ok)
        self.assertTrue(any("hourly_rate" in reason for reason in result.reasons))

    def test_verbatim_quote_still_grounds_when_it_matches_the_source(self) -> None:
        from localpilot.extract import assemble_extraction

        payload = held_out_extraction()
        payload["facts"] = [item for item in payload["facts"] if item["field"] != "source_email_identifier"]
        result = assemble_extraction(
            payload,
            source_text=HELD_OUT_SOURCE,
            message_identity="TASK-009",
            expected_source=HELD_OUT_PATH,
            require_value_grounding=True,
        )
        self.assertTrue(result.ok, result.reasons)

    def test_out_of_range_line_reference_is_rejected(self) -> None:
        from localpilot.extract import evidence_in_source

        self.assertFalse(evidence_in_source("L99", HELD_OUT_SOURCE))

    def test_numbered_line_citation_resolves_when_copied_text_matches(self) -> None:
        from localpilot.extract import evidence_in_source, resolve_evidence_reference, value_supported_by_source

        citation = "L2: Jordan Hale, ID NH-1001, is joining Support as Analyst, contractor,"
        self.assertTrue(evidence_in_source(citation, HELD_OUT_SOURCE))
        self.assertIn("NH-1001", resolve_evidence_reference(citation, HELD_OUT_SOURCE))
        self.assertTrue(value_supported_by_source("employee_id", "NH-1001", citation, HELD_OUT_SOURCE))

    def test_numbered_line_citation_with_mismatched_copied_text_is_rejected(self) -> None:
        from localpilot.extract import evidence_in_source

        citation = "L2: Jordan Hale, ID NH-1099, is joining Support as Analyst, contractor,"
        self.assertFalse(evidence_in_source(citation, HELD_OUT_SOURCE))

    def test_numbered_line_citation_expands_across_a_wrapped_source_span(self) -> None:
        from localpilot.extract import evidence_in_source, resolve_evidence_reference, value_supported_by_source

        citation = (
            "L2: Jordan Hale, ID NH-1001, is joining Support as Analyst, contractor, "
            "start 4 Mar 2027."
        )
        self.assertTrue(evidence_in_source(citation, HELD_OUT_SOURCE))
        resolved = resolve_evidence_reference(citation, HELD_OUT_SOURCE)
        self.assertIn("4 Mar 2027", resolved)
        self.assertTrue(value_supported_by_source("start_date", "2027-03-04", citation, HELD_OUT_SOURCE))


if __name__ == "__main__":
    unittest.main()
