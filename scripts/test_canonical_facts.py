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
# The French markers are the counterpart of the French patterns below:
# a guard that fires on French text but only accepts English labels
# would condemn correctly-labelled French legacy blocks. "hérité" and
# "n'existe plus" are the FR equivalents of the bare "legacy" / "no
# longer"; the rest mirror their English neighbours phrase for phrase.
#
# Three groups were added when the patterns were broadened. Each is a
# phrase the corpus already uses to label something, never a bare word:
#   - "2014 tell/phrasing/form": the repo's existing ways of naming a
#     pattern in order to proscribe it, alongside the "2014 syntax" and
#     "2014 pattern" already listed.
#   - "house framework/extension": the established label for a
#     deliberate non-canon extension ("**House framework, labeled as
#     such.**" heads three reference docs).
#   - "do not add", "merged into one" and their kin: negations and
#     merge-statements that only appear when a line is asserting the
#     2024 rule, not contradicting it.
ALLOWED_CONTEXT_MARKERS = (
    "legacy", "flag as",
    "no longer", "there is no", "not 2024", "pas 2024",
    "2014 pattern", "2014 syntax", "2014 rules",
    "2014 tell", "2014 phrasing", "2014 form",
    "house framework", "house extension", "house rule",
    "do not add", "drops the 2014", "dropped the 2014",
    "merged into one", "merged into a", "merge into a",
    "hérité", "herité", "n'existe plus", "il n'y a pas",
    "motif 2014", "syntaxe 2014", "règles 2014", "regles 2014",
    "n'ajoutez pas", "ne pas ajouter", "cadre maison",
)

CONTEXT_WINDOW = 3


CANONICAL_FACTS = (
    Fact(
        fact_id="no-surprise-round",
        forbidden=r"surprise round|round de surprise|tour de surprise"
                  r"|surprised[^\n]{0,60}"
                  r"(?:skips?|loses?|forfeits?)\s+(?:its|their|his|her)"
                  r"[^\n]{0,20}turn"
                  r"|créatures? surprises?[^\n]{0,60}"
                  r"(?:perd|perdent|ne joue|ne jouent)",
        rationale="2024 replaced the surprise round with Disadvantage "
                  "on the surprised creature's initiative roll.",
        from_baseline_delta=True,
    ),
    Fact(
        fact_id="potion-bonus-action",
        forbidden=r"potion[^\n]{0,80}"
                  r"\b(?:as an|takes an|costs an|requires an|uses an"
                  r"|spends? an|is an)\s+Action\b"
                  r"|\b(?:an|your|one)\s+Action\b[^\n]{0,40}"
                  r"\b(?:drink|quaff|imbibe)\w*\b[^\n]{0,25}potion"
                  r"|potion[^\n]{0,80}"
                  r"(?:coûte|coute|prend|nécessite|necessite|demande"
                  r"|requiert)\s+une\s+action\b(?!\s+bonus)",
        rationale="2024 makes drinking a potion a Bonus Action.",
        from_baseline_delta=True,
    ),
    Fact(
        fact_id="lair-regional-dropped",
        forbidden=r"(?:Lair Actions?|Regional Effects?|Mythic Actions?"
                  r"|Actions? de repaire|Effets? régionaux"
                  r"|Actions? mythiques?)[^\n]{0,60}"
                  # Bare "Expected" is deliberately absent: the
                  # validator's report tables read "| Lair actions |
                  # None | None expected at CR 1 |", which asserts the
                  # opposite. The assertive phrasing is caught by
                  # "expected to have" in the reversed alternation below.
                  r"\b(?:Standard|Required|Mandatory"
                  r"|standard sub-header|obligatoires?|requises?"
                  r"|attendues?)"
                  r"|\b(?:required|mandatory|expected to have"
                  r"|obligatoire de|doit (?:avoir|inclure))\b[^\n]{0,60}"
                  r"(?:Lair Actions?|Regional Effects?|Mythic Actions?"
                  r"|Actions? de repaire|Effets? régionaux"
                  r"|Actions? mythiques?)",
        rationale="The 2024 Monster Manual dropped lair actions, "
                  "regional effects, and mythic actions; all three "
                  "survive only as labelled Legacy opt-in content.",
        from_baseline_delta=True,
    ),
    Fact(
        fact_id="immunities-merged",
        forbidden=r"Condition Immunities"
                  r"|Immunités?\s+(?:aux|contre les)\s+(?:états|etats"
                  r"|conditions)"
                  r"|\b(?:condition|état)s?\b[^\n]{0,40}"
                  r"\b(?:own|separate|distinct|séparée?s?|propre)\s+"
                  r"(?:line|field|ligne|champ)",
        rationale="2024 merges damage and condition immunities into one "
                  "Immunities line.",
        from_baseline_delta=True,
    ),
    Fact(
        fact_id="additive-budgets",
        forbidden=r"(?:multiplier|multiplicateur|multipl(?:y|ie[rz]?))"
                  r"[^\n]{0,60}"
                  r"(?:group size|taille de groupe|number of monsters|"
                  r"nombre de monstres|how many creatures|creature count|"
                  r"nombre de créatures)"
                  # The bare noun is not the contradiction — the repo
                  # names the 2014 multiplier constantly in order to
                  # deny it ("no group-size multiplier", "not an XP
                  # multiplier", "the 2024 DMG drops the 2014 ... XP
                  # multiplier"). What contradicts the fact is an
                  # instruction to apply one, so a verb is required.
                  r"|(?:appl(?:y|ies|ied|ying)|uses?|using"
                  r"|multiplied by|multiply by)[^\n]{0,40}"
                  r"(?:encounter|XP|experience)\s+multipliers?"
                  r"|(?:appliqu|multipli)\w*[^\n]{0,40}multiplicateurs?",
        rationale="2024 encounter budgets are additive; there is no "
                  "group-size XP multiplier.",
        from_baseline_delta=True,
    ),
    Fact(
        fact_id="three-attitudes",
        forbidden=r"(?:five|5|cinq)[- ](?:state|attitude|point|états?"
                  r"|points?)[^\n]{0,40}"
                  r"(?:ladder|scale|DMG 2024|track|relationship|échelle"
                  r"|jauge|piste|relation)"
                  # 80 rather than 60 because the claim this was built
                  # from spans a full hard-wrapped line: "Attitude
                  # ladder governs success (Hostile → Indifferent →
                  # Friendly / → Helpful)" puts 67 characters between
                  # the two halves.
                  r"|\battitudes?\b[^\n]{0,80}"
                  r"\b(?:Helpful|Unfriendly|Allied|Serviable|Inamical"
                  r"|Alliée?)\b"
                  r"|\b(?:Helpful|Unfriendly|Serviable|Inamical)\b"
                  r"[^\n]{0,80}\battitudes?\b",
        rationale="2024 defines three attitudes (Friendly, Indifferent, "
                  "Hostile) plus the Influence action.",
        from_baseline_delta=True,
    ),
    Fact(
        fact_id="attack-roll-syntax",
        forbidden=r"(?:Melee|Ranged) (?:Weapon|Spell) Attack:"
                  r"|to hit with spell attacks"
                  r"|Attaque d'(?:arme|un sort)\s+"
                  r"(?:au corps à corps|à distance)"
                  r"|Attaque de sort\s+(?:au corps à corps|à distance)",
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
        forbidden=r"At Higher Levels?\b|Aux niveaux supérieurs"
                  r"|using a spell slot of \d+(?:st|nd|rd|th) level or "
                  r"higher"
                  r"|emplacement de sort de niveau \d+(?:er|e)? ou "
                  r"supérieur",
        rationale="2024 renamed the scaling header to 'Using a "
                  "Higher-Level Spell Slot'.",
    ),
    Fact(
        fact_id="habitat-treasure-not-fields",
        forbidden=r"(?:Habitat|Treasure|Trésor)[^\n]{0,60}"
                  r"\b(?:is a required|are required|required field|"
                  r"must be present|standard 2024 field|champ requis|"
                  r"champs? obligatoires?)"
                  r"|\b(?:add|include|ajoute[rz]?|inclure)\b[^\n]{0,60}"
                  r"(?:Habitat|Treasure|Trésor)[^\n]{0,60}"
                  r"\b(?:fields?|lines?)\b"
                  r"|\b(?:champs?|lignes?)\s+(?:Habitat|Treasure|Trésor)",
        rationale="Habitat and Treasure are not 2024 stat block "
                  "fields — the baseline (section 5) defines no such "
                  "fields, and monster-creator emits them as "
                  "narrative prose under Ecology, never as "
                  "stat block lines.",
    ),
)


def scan_text(text: str, fact: Fact) -> list[int]:
    """Return 1-indexed line numbers where `fact` is contradicted
    outside an allowed context.

    Each line is matched joined to its successor. Markdown here is
    hard-wrapped near 72 columns, so a claim whose two halves land on
    either side of the wrap is invisible to a line-by-line match however
    well the regex is written — the four-tier attitude ladder in
    encounter-types-2024.md wrapped between "Friendly" and "Helpful" and
    survived the first guard on nothing but that. Only matches that
    *start* on the current line count, so a claim spanning the wrap is
    reported once, at the line where it begins."""
    pattern = re.compile(fact.forbidden, re.IGNORECASE)
    lines = text.splitlines()
    hits = []
    for index, line in enumerate(lines):
        successor = lines[index + 1] if index + 1 < len(lines) else ""
        joined = f"{line} {successor}" if successor else line
        match = next(
            (m for m in pattern.finditer(joined) if m.start() <= len(line)),
            None,
        )
        if match is None:
            continue
        window_start = max(0, index - CONTEXT_WINDOW)
        # The successor line joins the window only when the claim
        # actually runs into it: a marker there labels *this* claim.
        # Never otherwise, or a marker below could excuse the line above.
        window_end = index + 2 if match.end() > len(line) else index + 1
        window = " ".join(lines[window_start:window_end]).lower()
        if any(marker in window for marker in ALLOWED_CONTEXT_MARKERS):
            continue
        hits.append(index + 1)
    return hits


# examples/ is the versioned regression gallery — shipped output, held
# to the same standard as the skills that produce it. Scanning it found
# a French stat block carrying a separate "Immunités aux états" line.
# docs/ is deliberately excluded: the plans and reviews there quote the
# contradictions they exist to fix, so scanning them is pure noise.
SCANNED_DIRS = ("plugins", "examples")


def scan_repo(root: Path) -> list[str]:
    """Scan every .md under the scanned directories for unguarded
    contradictions."""
    failures = []
    paths = [p for d in SCANNED_DIRS for p in sorted((root / d).rglob("*.md"))]
    for path in paths:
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


# --- Coverage tables -------------------------------------------------
#
# The first guard matched the wording each contradiction happened to use
# when it was found, not the claim it makes. That left two systematic
# blind spots, and these two tables close them by construction: a fact
# added without an English paraphrase case and a French case fails the
# coverage tests below, so the gap cannot silently reopen.

# One English phrasing per fact that means the same thing as the
# contradiction the guard was built on, worded differently. Every one of
# these was invisible to the original regexes.
PARAPHRASE_CONTRADICTIONS = {
    "no-surprise-round":
        "Surprised creatures skip their first turn entirely.",
    "potion-bonus-action":
        "You may use your Action to drink a potion of healing.",
    "lair-regional-dropped":
        "Every CR 11+ boss is expected to have Lair Actions.",
    "immunities-merged":
        "Give condition immunities their own line in the stat block.",
    "additive-budgets":
        "Apply the encounter multiplier before comparing to the budget.",
    "three-attitudes":
        "The attitude ladder runs from Hostile up to Helpful.",
    "attack-roll-syntax":
        "*Fire Bolt.* Ranged Spell Attack: +9 to hit.",
    "scaling-label":
        "When you cast this spell using a spell slot of 3rd level or "
        "higher, the damage increases by 1d8.",
    "habitat-treasure-not-fields":
        "Each entry should include a Treasure line under the stat block.",
}

# One French phrasing per fact. Six of the nine facts were English-only
# in a repo that ships a jdr-fr plugin and maintains EN→FR vocabulary
# tables in stat-block-format-2024.md and trait-vocabulary-2024.md — the
# terms below are taken from those tables, not invented.
FRENCH_CONTRADICTIONS = {
    "no-surprise-round":
        "Le combat s'ouvre par un round de surprise.",
    "potion-bonus-action":
        "Boire une potion coûte une action.",
    "lair-regional-dropped":
        "Les actions de repaire sont obligatoires pour un boss de FP 11+.",
    "immunities-merged":
        "Immunités aux états : charmé, terrorisé.",
    "additive-budgets":
        "Multipliez le total d'XP selon le nombre de créatures.",
    "three-attitudes":
        "L'attitude du PNJ passe d'Inamical à Serviable.",
    "attack-roll-syntax":
        "Griffe. Attaque d'arme au corps à corps : +7 au toucher.",
    "scaling-label":
        "**Aux niveaux supérieurs.** Les dégâts augmentent de 1d6.",
    "habitat-treasure-not-fields":
        "Ajoutez les champs Habitat et Trésor au bloc de statistiques.",
}


class ParaphraseCoverageTests(unittest.TestCase):
    def _fact(self, fact_id):
        return next(f for f in CANONICAL_FACTS if f.fact_id == fact_id)

    def test_every_fact_has_a_paraphrase_case(self):
        self.assertEqual(
            sorted(PARAPHRASE_CONTRADICTIONS),
            sorted(f.fact_id for f in CANONICAL_FACTS),
        )

    def test_every_paraphrase_is_flagged(self):
        for fact_id, text in PARAPHRASE_CONTRADICTIONS.items():
            with self.subTest(fact_id=fact_id):
                self.assertEqual(
                    scan_text(text + "\n", self._fact(fact_id)), [1]
                )


class FrenchCoverageTests(unittest.TestCase):
    def _fact(self, fact_id):
        return next(f for f in CANONICAL_FACTS if f.fact_id == fact_id)

    def test_every_fact_has_a_french_case(self):
        self.assertEqual(
            sorted(FRENCH_CONTRADICTIONS),
            sorted(f.fact_id for f in CANONICAL_FACTS),
        )

    def test_every_french_contradiction_is_flagged(self):
        for fact_id, text in FRENCH_CONTRADICTIONS.items():
            with self.subTest(fact_id=fact_id):
                self.assertEqual(
                    scan_text(text + "\n", self._fact(fact_id)), [1]
                )

    def test_french_legacy_label_allows(self):
        # Broadening into French is worthless if a French-labelled
        # legacy block then fails: the markers must speak French too.
        fact = self._fact("attack-roll-syntax")
        text = (
            "**Motif 2014 — à signaler comme hérité.**\n"
            "Griffe. Attaque d'arme au corps à corps : +7 au toucher.\n"
        )
        self.assertEqual(scan_text(text, fact), [])


class HardWrapTests(unittest.TestCase):
    """Markdown in this repo is hard-wrapped near 72 columns, so a claim
    whose two halves straddle the wrap is invisible to a line-by-line
    match no matter how good the regex is. That is not a hypothetical:
    the four-tier attitude ladder in encounter-types-2024.md wrapped
    between "Friendly" and "Helpful" and survived the first guard."""

    def _fact(self, fact_id):
        return next(f for f in CANONICAL_FACTS if f.fact_id == fact_id)

    def test_claim_split_across_a_hard_wrap_is_flagged(self):
        fact = self._fact("three-attitudes")
        text = (
            "- Attitude ladder governs success (Hostile → Indifferent "
            "→ Friendly\n"
            "  → Helpful)\n"
        )
        self.assertEqual(scan_text(text, fact), [1])

    def test_wrapped_claim_is_reported_once_at_its_first_line(self):
        # A claim that spans the wrap must not be counted twice, once
        # for the line it starts on and once for the line it ends on.
        fact = self._fact("three-attitudes")
        text = (
            "filler\n"
            "- Attitude ladder governs success (Hostile → Indifferent "
            "→ Friendly\n"
            "  → Helpful)\n"
        )
        self.assertEqual(scan_text(text, fact), [2])

    def test_marker_on_the_wrapped_continuation_line_allows(self):
        # When the claim spans two lines, a marker sitting on the second
        # of them still labels that claim.
        fact = self._fact("three-attitudes")
        text = (
            "- Attitude ladder governs success (Hostile → Indifferent "
            "→ Friendly\n"
            "  → Helpful) — legacy 2014 ladder, not 2024 canon\n"
        )
        self.assertEqual(scan_text(text, fact), [])


class FalsePositiveTests(unittest.TestCase):
    """Each broadened regex is pinned against the specific real-repo
    passage it could plausibly swallow. Broadening that flags correct
    content trains the reader to ignore the guard."""

    def _fact(self, fact_id):
        return next(f for f in CANONICAL_FACTS if f.fact_id == fact_id)

    def test_correct_bonus_action_potion_is_not_flagged(self):
        fact = self._fact("potion-bonus-action")
        text = (
            "Drinking a potion takes a Bonus Action in 2024.\n"
            "Boire une potion coûte une action bonus.\n"
        )
        self.assertEqual(scan_text(text, fact), [])

    def test_osr_reaction_table_is_not_an_attitude_claim(self):
        # The B/X reaction roll genuinely has six results. A converter
        # documenting the OSR system's own table is not claiming
        # anything about 5e 2024 attitudes.
        fact = self._fact("three-attitudes")
        text = (
            "  - **Reaction roll** (2d6 vs monster reaction table: "
            "Hostile,\n"
            "    Unfriendly, Cautious, Indifferent, Friendly, Helpful).\n"
        )
        self.assertEqual(scan_text(text, fact), [])

    def test_merged_immunities_statement_is_not_flagged(self):
        # The baseline says the two merge — the correct 2024 claim,
        # phrased with both words adjacent.
        fact = self._fact("immunities-merged")
        text = (
            "Damage immunities and immunities to conditions merge into a\n"
            "single Immunities line.\n"
        )
        self.assertEqual(scan_text(text, fact), [])

    def test_habitat_as_narrative_heading_is_not_flagged(self):
        fact = self._fact("habitat-treasure-not-fields")
        text = "### Habitat and Ecology\n\nThe creature nests in ruins.\n"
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

    def test_the_shipped_examples_are_scanned(self):
        """A guard that reads the skills but not the output they ship is
        half a guard — examples/ held a real defect while plugins/ was
        green. Asserting the directory is non-empty keeps this honest:
        pointing SCANNED_DIRS at nothing would otherwise stay green."""
        root = Path(__file__).resolve().parents[1]
        self.assertIn("examples", SCANNED_DIRS)
        self.assertTrue(list((root / "examples").rglob("*.md")))


if __name__ == "__main__":
    unittest.main()
