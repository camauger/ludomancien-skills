#!/usr/bin/env python3
"""Guards the 2024 canonical facts against silent contradiction.

Every fact in CANONICAL_FACTS states something the repo has decided is
true of D&D 5e 2024. Each carries a regex matching the *opposite*
claim. The scan walks every .md under plugins/ and fails when a fact is
contradicted outside an allowed context (a Legacy-labelled block, a rule
naming the pattern in order to forbid it, or a documented known site).

This is the P0 verification greps, made permanent: it catches not only
today's contradictions but the next one.

Run with:
    python -m unittest scripts.test_canonical_facts
"""

from __future__ import annotations

import re
import unittest
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Fact:
    fact_id: str
    forbidden: str          # regex matching the CONTRARY claim
    rationale: str
    from_baseline_delta: bool = False
    known_sites: tuple = ()  # legitimate relative paths, documented


# A hit is allowed if one of these markers appears on its line or in the
# 3 lines that precede it. Covers Legacy blocks, negations ("there is no
# surprise round"), and rules that name a pattern in order to forbid it
# ("flag as legacy 2014 syntax").
#
# Each marker here is a phrase that only shows up when a line is
# actually LABELLING the forbidden pattern as legacy/forbidden — never
# a bare common word. An earlier version used bare "2014", "dropped",
# "avoid", "instead of": all four co-occur constantly with genuine,
# unguarded contradictions in ordinary prose ("since the 2014 Monster
# Manual", "damage dropped to half", "GMs should avoid...", "instead of
# using a different one") and silently suppressed them. "legacy" and
# "flag as" stay bare because nothing in the corpus uses either word
# for anything other than marking legacy/forbidden content.
ALLOWED_CONTEXT_MARKERS = (
    "legacy", "flag as",
    "no longer", "there is no", "not 2024", "pas 2024",
    "2014 pattern", "2014 syntax", "2014 rules",
)

CONTEXT_WINDOW = 3


CANONICAL_FACTS = (
    Fact(
        fact_id="no-surprise-round",
        forbidden=r"surprise round",
        rationale="2024 replaced the surprise round with Disadvantage "
                  "on the surprised creature's initiative roll.",
        from_baseline_delta=True,
    ),
    Fact(
        fact_id="potion-bonus-action",
        forbidden=r"potion[^\n]{0,80}\b(?:as an|takes an|costs an)\s+Action",
        rationale="2024 makes drinking a potion a Bonus Action.",
        from_baseline_delta=True,
    ),
    Fact(
        fact_id="lair-regional-dropped",
        forbidden=r"(?:Lair Actions?|Regional Effects?|Mythic Actions?)[^\n]{0,60}"
                  r"\b(?:Standard|Required|standard sub-header)",
        rationale="The 2024 Monster Manual dropped lair actions, "
                  "regional effects, and mythic actions; all three "
                  "survive only as labelled Legacy opt-in content.",
        from_baseline_delta=True,
    ),
    Fact(
        fact_id="immunities-merged",
        forbidden=r"Condition Immunities",
        rationale="2024 merges damage and condition immunities into one "
                  "Immunities line.",
        from_baseline_delta=True,
    ),
    Fact(
        fact_id="additive-budgets",
        forbidden=r"(?:multiplier|multiplicateur|multiply)[^\n]{0,60}"
                  r"(?:group size|taille de groupe|number of monsters|"
                  r"how many creatures|creature count)",
        rationale="2024 encounter budgets are additive; there is no "
                  "group-size XP multiplier.",
        from_baseline_delta=True,
    ),
    Fact(
        fact_id="three-attitudes",
        forbidden=r"(?:five|5)[- ](?:state|attitude|point)[^\n]{0,40}"
                  r"(?:ladder|scale|DMG 2024|track|relationship)",
        rationale="2024 defines three attitudes (Friendly, Indifferent, "
                  "Hostile) plus the Influence action.",
        from_baseline_delta=True,
    ),
    Fact(
        fact_id="attack-roll-syntax",
        forbidden=r"(?:Melee|Ranged) Weapon Attack:|to hit with spell attacks",
        rationale="2024 uses *Melee Attack Roll:* / *Ranged Attack "
                  "Roll:*; the 2014 form is the most identifiable tell.",
        known_sites=(
            # The "### 5e Stat Block" heading two paragraphs above this
            # fenced example (5e-to-osr-translation.md:53) already
            # labels it "(2014-era source example — Legacy syntax,
            # shown as input)" — it is deliberately verbatim 2014
            # syntax, kept intact so readers can compare it line-by-line
            # against the B/X, OSE, and Shadowdark conversions that
            # follow. The label sits ~20 lines above the attack lines,
            # outside the guard's 3-line window, so it cannot be
            # rescued by proximity without either rewording the quoted
            # game text (which would falsify the example) or widening
            # the window for every fact. Documented here instead.
            "plugins/ttrpg-editorial/skills/adventure-converter/references/5e-to-osr-translation.md",
        ),
    ),
    Fact(
        fact_id="scaling-label",
        forbidden=r"At Higher Levels",
        rationale="2024 renamed the scaling header to 'Using a "
                  "Higher-Level Spell Slot'.",
    ),
    Fact(
        fact_id="habitat-treasure-not-fields",
        forbidden=r"(?:Habitat|Treasure)[^\n]{0,60}"
                  r"\b(?:is a required|are required|required field|"
                  r"must be present|standard 2024 field)"
                  r"|\badd\b[^\n]{0,60}(?:Habitat|Treasure)[^\n]{0,60}"
                  r"\bfields?\b",
        rationale="Habitat and Treasure are not 2024 stat block "
                  "fields — the baseline (section 5) defines no such "
                  "fields, and monster-creator emits them as "
                  "narrative prose under Ecology, never as "
                  "stat block lines.",
    ),
)


def scan_text(text: str, fact: Fact) -> list[int]:
    """Return 1-indexed line numbers where `fact` is contradicted
    outside an allowed context."""
    pattern = re.compile(fact.forbidden, re.IGNORECASE)
    lines = text.splitlines()
    hits = []
    for index, line in enumerate(lines):
        if not pattern.search(line):
            continue
        window_start = max(0, index - CONTEXT_WINDOW)
        window = " ".join(lines[window_start:index + 1]).lower()
        if any(marker in window for marker in ALLOWED_CONTEXT_MARKERS):
            continue
        hits.append(index + 1)
    return hits


def scan_repo(root: Path) -> list[str]:
    """Scan every .md under plugins/ for unguarded contradictions."""
    failures = []
    for path in sorted((root / "plugins").rglob("*.md")):
        rel = path.relative_to(root).as_posix()
        text = path.read_text(encoding="utf-8", errors="replace")
        for fact in CANONICAL_FACTS:
            if rel in fact.known_sites:
                continue
            for line_no in scan_text(text, fact):
                failures.append(
                    f"{rel}:{line_no}: contradicts '{fact.fact_id}' — "
                    f"{fact.rationale}"
                )
    return failures


class ScanTextTests(unittest.TestCase):
    def _fact(self, fact_id):
        return next(f for f in CANONICAL_FACTS if f.fact_id == fact_id)

    def test_bare_contradiction_is_flagged(self):
        fact = self._fact("lair-regional-dropped")
        text = "| Lair Actions | Standard for major bosses | |\n"
        self.assertEqual(scan_text(text, fact), [1])

    def test_mythic_actions_bare_contradiction_is_flagged(self):
        fact = self._fact("lair-regional-dropped")
        text = "| Mythic Actions | Standard for CR 20+ bosses | |\n"
        self.assertEqual(scan_text(text, fact), [1])

    def test_legacy_marker_on_same_line_allows(self):
        fact = self._fact("lair-regional-dropped")
        text = "| Lair Actions (Legacy) | Standard for major bosses | |\n"
        self.assertEqual(scan_text(text, fact), [])

    def test_legacy_marker_three_lines_above_allows(self):
        fact = self._fact("lair-regional-dropped")
        text = (
            "## Legacy options\n"
            "\n"
            "\n"
            "| Lair Actions | Standard for major bosses | |\n"
        )
        self.assertEqual(scan_text(text, fact), [])

    def test_legacy_marker_four_lines_above_does_not_allow(self):
        fact = self._fact("lair-regional-dropped")
        text = (
            "## Legacy options\n"
            "\n"
            "\n"
            "\n"
            "| Lair Actions | Standard for major bosses | |\n"
        )
        self.assertEqual(scan_text(text, fact), [5])

    def test_negation_allows(self):
        fact = self._fact("no-surprise-round")
        text = "There is no surprise round in 2024.\n"
        self.assertEqual(scan_text(text, fact), [])

    def test_rule_naming_the_pattern_allows(self):
        fact = self._fact("attack-roll-syntax")
        text = "`Melee Weapon Attack:` — flag as legacy 2014 syntax.\n"
        self.assertEqual(scan_text(text, fact), [])

    # --- Regression tests: four working bypasses a code review found in
    # the original ALLOWED_CONTEXT_MARKERS. Bare "2014", "dropped",
    # "avoid", and "instead of" co-occur with genuine, unguarded
    # contradictions constantly in ordinary prose and were silently
    # suppressing them. Each case below must now be flagged.

    def test_instead_of_bypass_now_flagged(self):
        fact = self._fact("scaling-label")
        text = (
            "At Higher Levels, you can upcast this spell instead of "
            "using a different one.\n"
        )
        self.assertEqual(scan_text(text, fact), [1])

    def test_bare_2014_bypass_now_flagged(self):
        fact = self._fact("immunities-merged")
        text = (
            "Condition Immunities: Frightened, Charmed (unchanged "
            "since the 2014 Monster Manual).\n"
        )
        self.assertEqual(scan_text(text, fact), [1])

    def test_mythic_actions_required_paraphrase_within_60_window_flagged(self):
        # Regression: the lair-regional-dropped window was narrowed to
        # {0,20} to dodge a false positive in action-economy-audit.md
        # instead of fixing that file's content. The window is back at
        # {0,60}; this is the reviewer's constructed contradiction that
        # must be caught at that width.
        fact = self._fact("lair-regional-dropped")
        text = (
            "Mythic Actions, much like Lair Actions before them, "
            "remain a Required section of the stat block.\n"
        )
        self.assertEqual(scan_text(text, fact), [1])

    def test_dropped_bypass_now_flagged(self):
        fact = self._fact("lair-regional-dropped")
        text = (
            "| Lair Actions | Standard for major bosses (damage dropped "
            "to half in the lair) | |\n"
        )
        self.assertEqual(scan_text(text, fact), [1])

    def test_avoid_bypass_now_flagged(self):
        fact = self._fact("attack-roll-syntax")
        text = (
            "Melee Weapon Attack: +7 to hit — GMs should avoid using "
            "this monster indoors.\n"
        )
        self.assertEqual(scan_text(text, fact), [1])

    # --- Regression tests: three forbidden regexes were too literal to
    # fire on natural paraphrase. Each case below is a real-world
    # phrasing that must now be caught.

    def test_potion_bonus_action_paraphrase_across_period(self):
        fact = self._fact("potion-bonus-action")
        text = "This potion cures poison. Drinking it takes an Action.\n"
        self.assertEqual(scan_text(text, fact), [1])

    def test_additive_budgets_multiply_paraphrase(self):
        fact = self._fact("additive-budgets")
        text = (
            "Multiply the XP total based on how many creatures are "
            "present.\n"
        )
        self.assertEqual(scan_text(text, fact), [1])

    def test_three_attitudes_five_point_paraphrase(self):
        fact = self._fact("three-attitudes")
        text = "Use a five-point relationship track from Hostile to Friendly.\n"
        self.assertEqual(scan_text(text, fact), [1])

    def test_habitat_treasure_required_claim_is_flagged(self):
        fact = self._fact("habitat-treasure-not-fields")
        text = "Treasure is a required field in the 2024 stat block.\n"
        self.assertEqual(scan_text(text, fact), [1])

    def test_habitat_treasure_add_as_fields_instruction_is_flagged(self):
        # Regression: the habitat-treasure-not-fields regex was shaped
        # to miss this exact phrasing (found verbatim in
        # 5e-2014-to-2024-deltas.md before it was corrected). It must
        # now catch an instruction to add Habitat/Treasure as fields,
        # "+"-joined and all.
        fact = self._fact("habitat-treasure-not-fields")
        text = (
            "Add Habitat + Treasure fields, restructure action blocks "
            "to 2024 layout.\n"
        )
        self.assertEqual(scan_text(text, fact), [1])

    def test_habitat_treasure_narrative_prose_allowed(self):
        fact = self._fact("habitat-treasure-not-fields")
        text = (
            "Habitat and Treasure are not stat block fields. "
            "monster-creator emits them as narrative prose under "
            "Lore and Ecology.\n"
        )
        self.assertEqual(scan_text(text, fact), [])


class FactsTableTests(unittest.TestCase):
    def test_every_fact_id_is_unique(self):
        ids = [f.fact_id for f in CANONICAL_FACTS]
        self.assertEqual(len(ids), len(set(ids)))

    def test_every_fact_has_a_rationale(self):
        for fact in CANONICAL_FACTS:
            self.assertTrue(fact.rationale.strip(), fact.fact_id)

    def test_every_baseline_delta_has_a_guard(self):
        """Adding a 2024 delta to the baseline without writing its guard
        must fail: the doc and the guard cannot drift apart."""
        baseline = (
            Path(__file__).resolve().parents[1]
            / "plugins" / "ttrpg-creation" / "references"
            / "5e-2024-baseline.md"
        )
        text = baseline.read_text(encoding="utf-8", errors="replace")
        section = text.split("## 6. 2024 Deltas")[1]
        bullets = [
            line for line in section.splitlines()
            if line.startswith("- **")
        ]
        sourced = [f for f in CANONICAL_FACTS if f.from_baseline_delta]
        self.assertEqual(
            len(bullets), len(sourced),
            f"baseline section 6 has {len(bullets)} deltas but "
            f"{len(sourced)} facts are marked from_baseline_delta",
        )


class RealRepoTests(unittest.TestCase):
    def test_repo_has_no_unguarded_contradiction(self):
        root = Path(__file__).resolve().parents[1]
        failures = scan_repo(root)
        self.assertEqual(failures, [], "\n" + "\n".join(failures))


if __name__ == "__main__":
    unittest.main()
