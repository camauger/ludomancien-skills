#!/usr/bin/env python3
"""Unit tests for scripts/playtest_orchestrator.py's parsing and rendering.

Covers the vocabulary fix that replaced the retired `note` severity with
`info` (the plugin-wide contract in
`../../../references/output-contract.md` only ever defined
Critical/High/Medium/Low/Info — `note` was never a contract term):

  - the Severity literal set is exactly the five contract severities,
  - a model response using an `### Info` heading actually parses into
    Info-severity findings (previously silently dropped — the parser had
    no `info` key in its severity_headers table),
  - the per-severity count line SKILL.md promises
    ("Critical: n | High: n | Medium: n | Low: n | Info: n") is actually
    emitted by the findings renderer.

Run with:
    python -m unittest test_playtest_orchestrator
    (from this directory), or
    python -m unittest plugins.ttrpg-editorial.skills.ttrpg-playtest-orchestrator.scripts.test_playtest_orchestrator
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path
from typing import get_args

sys.path.insert(0, str(Path(__file__).resolve().parent))

import playtest_orchestrator as po  # noqa: E402


class SeverityLiteralTests(unittest.TestCase):
    def test_severity_set_is_exactly_the_contract_five(self) -> None:
        # ../../../references/output-contract.md defines exactly these
        # five severities. `note` is not one of them and must not appear.
        self.assertEqual(
            set(get_args(po.Severity)),
            {"critical", "high", "medium", "low", "info"},
        )

    def test_severity_order_keys_match_the_literal(self) -> None:
        self.assertEqual(set(po.SEVERITY_ORDER.keys()), set(get_args(po.Severity)))

    def test_no_stale_note_key_anywhere_in_severity_order(self) -> None:
        self.assertNotIn("note", po.SEVERITY_ORDER)


class ParseFindingsInfoSectionTests(unittest.TestCase):
    def test_info_heading_parses_into_info_findings(self) -> None:
        text = (
            "### Critical\n"
            "- **Room 3** — trap DC too high for tier. **Fix:** DC 18 -> 15.\n"
            "\n"
            "### Info\n"
            "- **Room 1** — flavor detail only. **Fix:** none needed.\n"
        )
        findings = po._parse_findings_from_markdown(text)
        severities = [f.severity for f in findings]
        self.assertIn("info", severities)
        info_findings = [f for f in findings if f.severity == "info"]
        self.assertEqual(len(info_findings), 1)
        self.assertEqual(info_findings[0].location, "Room 1")

    def test_critical_and_info_both_present_and_distinct(self) -> None:
        text = (
            "### Critical\n"
            "- **Boss fight** — undertuned. **Fix:** add a minion.\n"
            "### High\n"
            "- **Trap** — DC too high. **Fix:** lower DC.\n"
            "### Medium\n"
            "- **NPC** — motivation unclear. **Fix:** add a line.\n"
            "### Low\n"
            "- **Formatting** — inconsistent bolding. **Fix:** standardize.\n"
            "### Info\n"
            "- **Sidebar** — worth noting. **Fix:** none.\n"
        )
        findings = po._parse_findings_from_markdown(text)
        by_sev = {f.severity for f in findings}
        self.assertEqual(by_sev, {"critical", "high", "medium", "low", "info"})

    def test_old_notes_heading_no_longer_recognized(self) -> None:
        # The retired `### Notes` heading (pre-fix vocabulary) must not be
        # silently absorbed into a valid severity anymore -- it simply
        # produces no findings for that section, which is the honest
        # behavior for an unrecognized heading rather than masquerading as
        # a real severity.
        text = "### Notes\n- **X** — some old-vocabulary note. **Fix:** n/a.\n"
        findings = po._parse_findings_from_markdown(text)
        self.assertEqual(findings, [])


class SeverityCountLineTests(unittest.TestCase):
    def test_count_line_format(self) -> None:
        findings = [
            po.Finding(severity="critical", location="A", description="d", fix="f"),
            po.Finding(severity="critical", location="B", description="d", fix="f"),
            po.Finding(severity="high", location="C", description="d", fix="f"),
            po.Finding(severity="info", location="D", description="d", fix="f"),
        ]
        line = po._severity_count_line(findings)
        self.assertEqual(line, "Critical: 2 | High: 1 | Medium: 0 | Low: 0 | Info: 1")

    def test_count_line_all_zero_when_no_findings(self) -> None:
        line = po._severity_count_line([])
        self.assertEqual(line, "Critical: 0 | High: 0 | Medium: 0 | Low: 0 | Info: 0")

    def test_render_findings_by_severity_includes_count_line(self) -> None:
        findings = [
            po.Finding(severity="critical", location="A", description="d", fix="f"),
            po.Finding(severity="info", location="B", description="d", fix="f"),
        ]
        rendered = po._render_findings_by_severity(findings)
        self.assertIn("Critical: 1 | High: 0 | Medium: 0 | Low: 0 | Info: 1", rendered)
        self.assertIn("### Critical", rendered)
        self.assertIn("### Info", rendered)
        self.assertNotIn("### Notes", rendered)


if __name__ == "__main__":
    unittest.main()
