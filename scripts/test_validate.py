#!/usr/bin/env python3
"""Unit tests for scripts/validate.py's content-level checks.

Covers the four checks that catch phantom references and other
content-level defects a purely structural validator misses:

  - check_referenced_files: every references/*.md or scripts/*.py cited
    in a SKILL.md must exist on disk under the skill's directory.
  - check_scripts_compile: every *.py shipped in a plugin must compile.
  - description length > 1536 chars: error (was a silent warning).
  - check_cross_skill_refs: a backticked skill-like name that matches no
    known skill/agent/plugin is suspicious (warning).

Run with:
    python -m unittest scripts.test_validate
    (or, from scripts/:  python -m unittest test_validate)
"""

from __future__ import annotations

import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))

import validate  # noqa: E402


class CheckReferencedFilesTests(unittest.TestCase):
    def test_missing_reference_is_an_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            skill_dir = Path(tmp) / "fake-skill"
            skill_dir.mkdir()
            skill_md_text = (
                "---\nname: fake-skill\ndescription: x\n---\n\n"
                "Load `references/absent.md` for details.\n"
            )
            errors: list[str] = []
            validate.check_referenced_files(skill_dir, skill_md_text, errors)
            self.assertEqual(len(errors), 1)
            self.assertIn("references/absent.md", errors[0])

    def test_existing_reference_is_not_an_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            skill_dir = Path(tmp) / "fake-skill"
            (skill_dir / "references").mkdir(parents=True)
            (skill_dir / "references" / "present.md").write_text(
                "hi", encoding="utf-8"
            )
            skill_md_text = "Load `references/present.md` for details.\n"
            errors: list[str] = []
            validate.check_referenced_files(skill_dir, skill_md_text, errors)
            self.assertEqual(errors, [])

    def test_missing_script_reference_is_an_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            skill_dir = Path(tmp) / "fake-skill"
            skill_dir.mkdir()
            skill_md_text = "Run `scripts/missing_tool.py` on the input.\n"
            errors: list[str] = []
            validate.check_referenced_files(skill_dir, skill_md_text, errors)
            self.assertEqual(len(errors), 1)
            self.assertIn("scripts/missing_tool.py", errors[0])

    def test_sibling_skill_reference_without_dotdot_resolves(self) -> None:
        # A deprecated skill can point at the skill that superseded it by
        # naming it directly, e.g. `urban-d100-encounters/references/x.md`,
        # without a "../" prefix -- resolved relative to the skills/
        # directory (the citing skill's parent), not to skill_dir itself.
        with tempfile.TemporaryDirectory() as tmp:
            skills_root = Path(tmp) / "plugin" / "skills"
            skill_dir = skills_root / "old-skill"
            skill_dir.mkdir(parents=True)
            other_refs = skills_root / "new-skill" / "references"
            other_refs.mkdir(parents=True)
            (other_refs / "x.md").write_text("hi", encoding="utf-8")
            skill_md_text = "See `new-skill/references/x.md` instead.\n"
            errors: list[str] = []
            validate.check_referenced_files(skill_dir, skill_md_text, errors)
            self.assertEqual(errors, [])

    def test_plugin_level_reference_with_dotdot_resolves(self) -> None:
        # ../../references/<name>.md is the documented convention for
        # plugin-wide shared references cited from a skill two levels down
        # (plugin/skills/<skill>/../../references/... == plugin/references/...).
        with tempfile.TemporaryDirectory() as tmp:
            plugin_dir = Path(tmp) / "plugin"
            skill_dir = plugin_dir / "skills" / "fake-skill"
            skill_dir.mkdir(parents=True)
            (plugin_dir / "references").mkdir()
            (plugin_dir / "references" / "shared.md").write_text(
                "hi", encoding="utf-8"
            )
            skill_md_text = "See `../../references/shared.md` for the baseline.\n"
            errors: list[str] = []
            validate.check_referenced_files(skill_dir, skill_md_text, errors)
            self.assertEqual(errors, [])

    def test_reference_into_another_plugin_is_an_error(self) -> None:
        # `../../../other-plugin/references/x.md` resolves in the repo, but
        # the install cache puts a version directory under each plugin
        # (cache/<marketplace>/<plugin>/<version>/), so the same path points
        # at nothing once installed. Only paths staying inside the plugin
        # survive installation.
        with tempfile.TemporaryDirectory() as tmp:
            plugins = Path(tmp) / "plugins"
            plugin_dir = plugins / "editorial"
            (plugin_dir / ".claude-plugin").mkdir(parents=True)
            skill_dir = plugin_dir / "skills" / "fake-skill"
            skill_dir.mkdir(parents=True)
            other_refs = plugins / "creation" / "references"
            other_refs.mkdir(parents=True)
            (other_refs / "base.md").write_text("hi", encoding="utf-8")
            skill_md_text = "See `../../../creation/references/base.md`.\n"
            errors: list[str] = []
            validate.check_referenced_files(skill_dir, skill_md_text, errors)
            self.assertEqual(len(errors), 1)
            self.assertIn("outside its plugin", errors[0])

    def test_plugin_level_reference_inside_marked_plugin_resolves(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            plugin_dir = Path(tmp) / "plugin"
            (plugin_dir / ".claude-plugin").mkdir(parents=True)
            skill_dir = plugin_dir / "skills" / "fake-skill"
            skill_dir.mkdir(parents=True)
            (plugin_dir / "references").mkdir()
            (plugin_dir / "references" / "shared.md").write_text(
                "hi", encoding="utf-8"
            )
            skill_md_text = "See `../../references/shared.md`.\n"
            errors: list[str] = []
            validate.check_referenced_files(skill_dir, skill_md_text, errors)
            self.assertEqual(errors, [])


class CheckReferenceDocsTests(unittest.TestCase):
    """The SKILL.md-only scan left every references/*.md unread, and a
    dead path inside one of them slipped through on exactly that hole.
    check_reference_docs closes it: the citations *inside* reference docs
    are held to the same standard as the ones in the SKILL.md."""

    def _skill(self, tmp: str) -> tuple[Path, Path]:
        plugin_dir = Path(tmp) / "plugin"
        skill_dir = plugin_dir / "skills" / "fake-skill"
        (skill_dir / "references").mkdir(parents=True)
        return plugin_dir, skill_dir

    def test_missing_reference_inside_a_reference_doc_is_an_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            plugin_dir, skill_dir = self._skill(tmp)
            (skill_dir / "references" / "guide.md").write_text(
                "Then load `references/absent.md` for the tables.\n",
                encoding="utf-8",
            )
            errors: list[str] = []
            validate.check_reference_docs(skill_dir, errors, plugin_dir)
            self.assertEqual(len(errors), 1)
            self.assertIn("references/absent.md", errors[0])
            self.assertIn("guide.md", errors[0])

    def test_sibling_reference_doc_resolves_from_skill_root(self) -> None:
        # `references/other.md` written inside references/guide.md means
        # the sibling doc — skill-root-relative, the way the SKILL.md
        # would have written it, not doubled into references/references/.
        with tempfile.TemporaryDirectory() as tmp:
            plugin_dir, skill_dir = self._skill(tmp)
            (skill_dir / "references" / "other.md").write_text(
                "hi", encoding="utf-8"
            )
            (skill_dir / "references" / "guide.md").write_text(
                "See `references/other.md`.\n", encoding="utf-8"
            )
            errors: list[str] = []
            validate.check_reference_docs(skill_dir, errors, plugin_dir)
            self.assertEqual(errors, [])

    def test_plugin_shared_reference_needs_four_levels_up(self) -> None:
        # From plugin/skills/<skill>/references/, the plugin's shared
        # references/ is FOUR levels up, not three. Getting that depth
        # wrong is the precise mistake this check has to catch, so the
        # correct depth must pass...
        with tempfile.TemporaryDirectory() as tmp:
            plugin_dir, skill_dir = self._skill(tmp)
            (plugin_dir / "references").mkdir()
            (plugin_dir / "references" / "shared.md").write_text(
                "hi", encoding="utf-8"
            )
            (skill_dir / "references" / "guide.md").write_text(
                "See `../../../references/shared.md`.\n", encoding="utf-8"
            )
            errors: list[str] = []
            validate.check_reference_docs(skill_dir, errors, plugin_dir)
            self.assertEqual(errors, [])

    def test_reference_doc_citing_nothing_real_still_fails_at_wrong_depth(
        self,
    ) -> None:
        # ...and a depth that lands outside the plugin must still fail,
        # even though every ancestor up to the plugin root is tried.
        with tempfile.TemporaryDirectory() as tmp:
            plugin_dir, skill_dir = self._skill(tmp)
            (skill_dir / "references" / "guide.md").write_text(
                "See `../../../../../references/nowhere.md`.\n",
                encoding="utf-8",
            )
            errors: list[str] = []
            validate.check_reference_docs(skill_dir, errors, plugin_dir)
            self.assertEqual(len(errors), 1)

    def test_plugin_level_reference_docs_are_scanned(self) -> None:
        # plugins/<plugin>/references/ holds the shared docs (the 2024
        # baseline among them) and belongs to no skill, so a skill-only
        # walk would never reach it.
        with tempfile.TemporaryDirectory() as tmp:
            plugin_dir = Path(tmp) / "plugin"
            (plugin_dir / "references").mkdir(parents=True)
            (plugin_dir / "references" / "baseline.md").write_text(
                "Cross-check `references/ghost.md` before editing.\n",
                encoding="utf-8",
            )
            errors: list[str] = []
            validate.check_reference_docs(plugin_dir, errors, plugin_dir)
            self.assertEqual(len(errors), 1)
            self.assertIn("references/ghost.md", errors[0])

    def test_reference_doc_citing_another_plugin_is_an_error(self) -> None:
        # Same rule as for a SKILL.md: the path resolves in the repo but
        # not in the versioned install cache.
        with tempfile.TemporaryDirectory() as tmp:
            plugins = Path(tmp) / "plugins"
            plugin_dir = plugins / "editorial"
            (plugin_dir / ".claude-plugin").mkdir(parents=True)
            refs = plugin_dir / "skills" / "fake-skill" / "references"
            refs.mkdir(parents=True)
            (refs / "format.md").write_text(
                "See `../../../../creation/references/base.md`.\n",
                encoding="utf-8",
            )
            (plugins / "creation" / "references").mkdir(parents=True)
            (plugins / "creation" / "references" / "base.md").write_text(
                "hi", encoding="utf-8"
            )
            errors: list[str] = []
            validate.check_reference_docs(refs.parent, errors, plugin_dir)
            self.assertEqual(len(errors), 1)
            self.assertIn("outside its plugin", errors[0])


class ValidateAgentReferencedFilesTests(unittest.TestCase):
    """validate_agent must run check_referenced_files, not just
    check_cross_skill_refs — an agent citing a references/*.md that
    doesn't exist on disk (e.g. a wrong relative-path depth) is exactly
    the phantom-reference failure mode the check exists to catch, and it
    must surface as an ERROR, not pass silently."""

    def test_agent_citing_missing_reference_is_an_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            plugin_dir = Path(tmp) / "plugin"
            agents_dir = plugin_dir / "agents"
            agents_dir.mkdir(parents=True)
            agent_file = agents_dir / "fake-agent.md"
            agent_file.write_text(
                "---\nname: fake-agent\ndescription: "
                + "x" * 40
                + "\n---\n\nSee `../references/absent.md` for details.\n",
                encoding="utf-8",
            )
            report = validate.Report()
            with patch.object(validate, "ROOT", Path(tmp)):
                validate.validate_agent(agent_file, report, {"fake-agent"})
            self.assertEqual(len(report.errors), 1)
            self.assertIn("references/absent.md", report.errors[0])
            # The message must name the file that actually carries the
            # dead citation. It used to say "<plugin>/agents/SKILL.md",
            # a path that exists nowhere, sending the reader hunting.
            self.assertIn("fake-agent.md", report.errors[0])
            self.assertNotIn("SKILL.md", report.errors[0])

    def test_agent_citing_existing_reference_is_not_an_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            plugin_dir = Path(tmp) / "plugin"
            agents_dir = plugin_dir / "agents"
            agents_dir.mkdir(parents=True)
            (plugin_dir / "references").mkdir()
            (plugin_dir / "references" / "present.md").write_text(
                "hi", encoding="utf-8"
            )
            agent_file = agents_dir / "fake-agent.md"
            agent_file.write_text(
                "---\nname: fake-agent\ndescription: "
                + "x" * 40
                + "\n---\n\nSee `../references/present.md` for details.\n",
                encoding="utf-8",
            )
            report = validate.Report()
            with patch.object(validate, "ROOT", Path(tmp)):
                validate.validate_agent(agent_file, report, {"fake-agent"})
            self.assertEqual(report.errors, [])


class CheckScriptsCompileTests(unittest.TestCase):
    def test_syntax_error_is_an_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            plugin_dir = Path(tmp) / "plugin"
            scripts_dir = plugin_dir / "skills" / "fake-skill" / "scripts"
            scripts_dir.mkdir(parents=True)
            (scripts_dir / "broken.py").write_text(
                "def f(:\n    pass\n", encoding="utf-8"
            )
            errors: list[str] = []
            validate.check_scripts_compile(plugin_dir, errors)
            self.assertEqual(len(errors), 1)
            self.assertIn("broken.py", errors[0])

    def test_valid_script_is_not_an_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            plugin_dir = Path(tmp) / "plugin"
            scripts_dir = plugin_dir / "skills" / "fake-skill" / "scripts"
            scripts_dir.mkdir(parents=True)
            (scripts_dir / "ok.py").write_text(
                "def f():\n    return 1\n", encoding="utf-8"
            )
            errors: list[str] = []
            validate.check_scripts_compile(plugin_dir, errors)
            self.assertEqual(errors, [])


class CheckDescriptionLengthTests(unittest.TestCase):
    def test_1600_char_description_is_an_error(self) -> None:
        desc = "x" * 1600
        errors: list[str] = []
        warnings: list[str] = []
        validate.check_description_length(desc, errors, warnings, "some/SKILL.md")
        self.assertEqual(len(errors), 1)
        self.assertEqual(warnings, [])

    def test_short_description_is_not_flagged_by_length_check(self) -> None:
        desc = "x" * 100
        errors: list[str] = []
        warnings: list[str] = []
        validate.check_description_length(desc, errors, warnings, "some/SKILL.md")
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_description_at_exactly_1536_is_not_an_error(self) -> None:
        desc = "x" * 1536
        errors: list[str] = []
        warnings: list[str] = []
        validate.check_description_length(desc, errors, warnings, "some/SKILL.md")
        self.assertEqual(errors, [])


class CheckCrossSkillRefsTests(unittest.TestCase):
    def test_unknown_skill_like_backtick_is_a_warning(self) -> None:
        all_names = {"real-skill-one", "real-skill-two"}
        skill_md_text = "See also `fake-skill-name` for related material.\n"
        warnings: list[str] = []
        validate.check_cross_skill_refs(all_names, skill_md_text, warnings)
        self.assertEqual(len(warnings), 1)
        self.assertIn("fake-skill-name", warnings[0])

    def test_known_skill_backtick_is_not_a_warning(self) -> None:
        all_names = {"real-skill-one", "real-skill-two"}
        skill_md_text = "See also `real-skill-one` for related material.\n"
        warnings: list[str] = []
        validate.check_cross_skill_refs(all_names, skill_md_text, warnings)
        self.assertEqual(warnings, [])

    def test_prefix_of_known_skill_on_tag_line_is_not_a_warning(self) -> None:
        # A backticked fragment that is a strict prefix of a real skill name
        # AND sits on a structural tag line (e.g. `mots-rares` next to the
        # real skill `mots-rares-jdr`, on a "Tags:" line) is not a broken
        # reference, so it must not warn.
        all_names = {"mots-rares-jdr"}
        skill_md_text = "Tags: `rare`, `mots-rares`.\n"
        warnings: list[str] = []
        validate.check_cross_skill_refs(all_names, skill_md_text, warnings)
        self.assertEqual(warnings, [])

    def test_prefix_of_known_skill_outside_tag_line_is_a_warning(self) -> None:
        # Bypass #1 from code review: the OLD implementation exempted a
        # prefix match anywhere in the document, not just on a tag line.
        # The same fragment used as prose ("the `mots-rares` skill") is not
        # a tag — it reads as a genuine, broken reference to
        # `mots-rares-jdr` and must warn. This exact string is already in
        # active use in the repo, so the collision is real, not hypothetical.
        all_names = {"mots-rares-jdr"}
        skill_md_text = "Complements the `mots-rares` skill for glossary depth.\n"
        warnings: list[str] = []
        validate.check_cross_skill_refs(all_names, skill_md_text, warnings)
        self.assertEqual(len(warnings), 1)
        self.assertIn("mots-rares", warnings[0])

    def test_prefix_of_external_allowlist_entry_is_a_warning(self) -> None:
        # Bypass #2 from code review: EXTERNAL_SKILL_ALLOWLIST entries were
        # folded into all_skill_names before the prefix-exclusion ran, so a
        # broken reference that happens to be a hyphen-boundary prefix of an
        # external name (e.g. `intimate-noir` vs. the real external skill
        # `intimate-noir-prose`) passed silently even though `intimate-noir`
        # is not a real skill anywhere, local or external. Must warn, even
        # on a tag line, even when the caller's set already includes the
        # allowlist (the function must defend against this itself).
        all_names = {"mots-rares-jdr"} | validate.EXTERNAL_SKILL_ALLOWLIST
        skill_md_text = "Tags: `intimate-noir`.\n"
        warnings: list[str] = []
        validate.check_cross_skill_refs(all_names, skill_md_text, warnings)
        self.assertEqual(len(warnings), 1)
        self.assertIn("intimate-noir", warnings[0])

    def test_genuine_external_skill_citation_is_not_a_warning(self) -> None:
        # The exact, correct name of a documented external skill is still a
        # legitimate citation and must not warn — only the prefix pool
        # excludes external names, not exact matches.
        all_names = {"mots-rares-jdr"} | validate.EXTERNAL_SKILL_ALLOWLIST
        skill_md_text = "See also `midjourney-sensual-art` for the full workflow.\n"
        warnings: list[str] = []
        validate.check_cross_skill_refs(all_names, skill_md_text, warnings)
        self.assertEqual(warnings, [])

    def test_single_word_backtick_is_ignored(self) -> None:
        all_names = {"real-skill-one"}
        skill_md_text = "Use the `python` command.\n"
        warnings: list[str] = []
        validate.check_cross_skill_refs(all_names, skill_md_text, warnings)
        self.assertEqual(warnings, [])


class CheckLastVerifiedTests(unittest.TestCase):
    """last-verified: YYYY-MM is the freshness stamp required on skills
    pinned to a fast-moving third-party platform (Midjourney,
    DriveThruRPG). Older than 6 months relative to "today" -> warning
    ("stale platform knowledge"), never an error (warnings don't fail the
    build). A malformed value must warn, never crash the validator."""

    def test_stale_last_verified_is_a_warning(self) -> None:
        warnings: list[str] = []
        validate.check_last_verified(
            "2025-04", warnings, "some/SKILL.md", today=date(2026, 8, 8)
        )
        self.assertEqual(len(warnings), 1)
        self.assertIn("stale platform knowledge", warnings[0])
        self.assertIn("2025-04", warnings[0])

    def test_recent_last_verified_is_not_a_warning(self) -> None:
        warnings: list[str] = []
        validate.check_last_verified(
            "2026-06", warnings, "some/SKILL.md", today=date(2026, 8, 8)
        )
        self.assertEqual(warnings, [])

    def test_exactly_six_months_is_not_a_warning(self) -> None:
        # 2026-02 -> 2026-08 is exactly 6 months, not yet "older than" 6.
        warnings: list[str] = []
        validate.check_last_verified(
            "2026-02", warnings, "some/SKILL.md", today=date(2026, 8, 8)
        )
        self.assertEqual(warnings, [])

    def test_seven_months_is_a_warning(self) -> None:
        warnings: list[str] = []
        validate.check_last_verified(
            "2026-01", warnings, "some/SKILL.md", today=date(2026, 8, 8)
        )
        self.assertEqual(len(warnings), 1)
        self.assertIn("stale platform knowledge", warnings[0])

    def test_malformed_value_is_a_warning_not_a_crash(self) -> None:
        warnings: list[str] = []
        try:
            validate.check_last_verified(
                "not-a-date", warnings, "some/SKILL.md", today=date(2026, 8, 8)
            )
        except Exception as exc:  # pragma: no cover - defensive
            self.fail(f"check_last_verified raised {exc!r} on malformed input")
        self.assertEqual(len(warnings), 1)
        self.assertIn("malformed", warnings[0])

    def test_malformed_month_is_a_warning_not_a_crash(self) -> None:
        warnings: list[str] = []
        validate.check_last_verified(
            "2025-13", warnings, "some/SKILL.md", today=date(2026, 8, 8)
        )
        self.assertEqual(len(warnings), 1)
        self.assertIn("malformed", warnings[0])


if __name__ == "__main__":
    unittest.main()
