"""Bounded header canonicalization for complete-record plans."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from test_plan import HEADERS, sample_plan


def prefixed_plan():
    plan = sample_plan()
    for cell in plan["cells"]:
        cell["header"] = f"{cell['table_col']} {cell['header']}"
    return plan


class HeaderCanonicalizationTests(unittest.TestCase):
    def test_matching_column_prefix_is_canonicalized_to_observed_header(self) -> None:
        from localpilot.plan import canonicalize_plan, validate_plan

        raw = prefixed_plan()
        result = canonicalize_plan(raw, observed_headers=HEADERS)
        self.assertTrue(result.ok, result.reasons)
        self.assertEqual(result.raw_plan["cells"][0]["header"], "A name")
        self.assertEqual(result.plan["cells"][0]["header"], "name")
        self.assertEqual(result.plan["cells"][1]["header"], "employee ID")
        self.assertEqual(len(result.normalizations), 17)
        self.assertEqual(result.normalizations[0]["table_col"], "A")
        self.assertEqual(result.normalizations[0]["from_header"], "A name")
        self.assertEqual(result.normalizations[0]["to_header"], "name")
        self.assertEqual(result.plan["cells"][1]["value"], raw["cells"][1]["value"])
        self.assertTrue(
            validate_plan(
                result.plan,
                observed_headers=HEADERS,
                preserved_name="Felix Ortega",
            ).ok
        )

    def test_already_canonical_headers_are_accepted_without_value_changes(self) -> None:
        from localpilot.plan import canonicalize_plan

        raw = sample_plan()
        result = canonicalize_plan(raw, observed_headers=HEADERS)
        self.assertTrue(result.ok, result.reasons)
        self.assertEqual(result.plan["cells"][7]["value"], raw["cells"][7]["value"])
        self.assertEqual(result.normalizations, [])

    def test_mismatched_prefix_is_rejected(self) -> None:
        from localpilot.plan import canonicalize_plan

        raw = sample_plan()
        raw["cells"][1]["header"] = "A employee ID"
        result = canonicalize_plan(raw, observed_headers=HEADERS)
        self.assertFalse(result.ok)
        self.assertTrue(any("prefix" in reason.lower() or "header" in reason.lower() for reason in result.reasons))

    def test_incorrect_header_is_rejected(self) -> None:
        from localpilot.plan import canonicalize_plan

        raw = sample_plan()
        raw["cells"][1]["header"] = "B Employee ID"
        result = canonicalize_plan(raw, observed_headers=HEADERS)
        self.assertFalse(result.ok)

    def test_duplicate_columns_are_rejected(self) -> None:
        from localpilot.plan import canonicalize_plan

        raw = prefixed_plan()
        raw["cells"][2]["table_col"] = "B"
        raw["cells"][2]["header"] = "B job title"
        result = canonicalize_plan(raw, observed_headers=HEADERS)
        self.assertFalse(result.ok)

    def test_missing_columns_are_rejected(self) -> None:
        from localpilot.plan import canonicalize_plan

        raw = prefixed_plan()
        raw["cells"] = raw["cells"][:-1]
        result = canonicalize_plan(raw, observed_headers=HEADERS)
        self.assertFalse(result.ok)

    def test_ambiguous_prefixed_header_is_rejected(self) -> None:
        from localpilot.plan import canonicalize_plan

        raw = sample_plan()
        raw["cells"][0]["header"] = "A A name"
        result = canonicalize_plan(raw, observed_headers=HEADERS)
        self.assertFalse(result.ok)


if __name__ == "__main__":
    unittest.main()
