#!/usr/bin/env python3
"""Unit tests for check_injection.py and check_sensory_match.py.

Written first (TDD): at the time this file is committed, neither
check_injection.py nor check_sensory_match.py exists yet, so running
this file is expected to fail with an ImportError — see task-23-report.md
for the recorded RED evidence.

The fixture below (FIXTURE_MD) is a 6-entry seven-field Markdown table
(SKILL.md section 6 format: number/title heading, then ► ◈ ● → ◆ ◇ ∞
field lines) built so that:

  - Entries 1 and 2 share a 12-word-long run in their ◇ (Gossip)
    fields ("no one at the docks ... hers") — well over the 6-word
    injection window, so check_injection must flag this pair.
  - Entries 3 and 4 share only a 3-word run in their ◇ fields
    ("they say the") before diverging — under the 6-word window, so
    check_injection must NOT flag this pair.
  - Entry 5's ◈ (Sensory) field names "docks" but every sensory
    descriptor in it (and in its ► and ◇ fields) is forge vocabulary
    (anvil, sparks, molten, quench) — no docks-lexicon word anywhere
    — so check_sensory_match must flag it.
  - Entry 6 is a clean control: its ◈ field names "market" and its
    descriptive fields genuinely use market-lexicon words (stalls,
    haggling, canvas, awnings, baskets, produce) — check_sensory_match
    must NOT flag it. This guards against a check that only ever
    warns and is never actually exercised negatively.

Run directly:
    python -m unittest plugins/ttrpg-tables/skills/urban-d100-encounters/scripts/test_checks.py

or from within the scripts/ directory:
    python -m unittest test_checks
"""

import os
import sys
import tempfile
import unittest
from pathlib import Path

# Make sibling modules importable regardless of how this file is invoked
# (as a path argument to `python -m unittest`, as a bare module name from
# within scripts/, or via `python test_checks.py`).
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import check_injection  # noqa: E402  (import after sys.path manipulation)
import check_sensory_match  # noqa: E402


FIXTURE_MD = """# Fixture: Anti-tic Test Encounters

### 1. Ambush at the Docks

► A cloaked figure grabs a boy's wrist at the edge of the docks, dragging him toward a waiting rowboat while he kicks and screams for help.
◈ Salt spray stings the eyes, rotting rope creaks against the pilings, gulls wheel and cry overhead.
● **Bren Cutter** — kidnapper-for-hire; wants the boy delivered before the tide turns; will kill anyone who delays him.
→ Fight Bren (AC 12, HP 9, dagger +3). Alert the harbor watch (DC 13 to reach them in time). Offer Bren coin to release the boy.
◆ The harbor watch patrols the docks only at the top of each hour; between patrols, the docks are effectively lawless.
◇ No one at the docks ever forgets a face, especially not hers — ask around before you cross her.
∞ If the boy is saved: Bren's employer sends a second, quieter crew within the week. If not: the boy's mother haunts the docks every dusk after.

### 2. The Moneylender's Collector

► A woman in a rain-soaked cloak corners a fishmonger outside his stall, showing him a ledger and demanding payment before sundown.
◈ Wet canvas flaps overhead, coins clink in a leather purse, distant thunder rolls over the rooftops.
● **Ilsa Vant** — moneylender's collector; wants the debt paid in full; will seize the stall's goods if refused.
→ Pay off the debt for the fishmonger. Negotiate a payment plan (DC 14 Persuasion). Investigate the moneylender's legality (DC 12 Investigation).
◆ Unlicensed moneylending carries a fine, but the Guard rarely enforces it against anyone with noble patronage.
◇ No one at the docks ever forgets a face, especially not hers — Ilsa's memory is longer than her ledger.
∞ If PCs intervene successfully: the fishmonger becomes a grateful, minor information source. If not: his stall is boarded up by week's end.

### 3. The Failing Footbridge

► A crumbling footbridge over the canal groans under a single pedestrian's weight, and chalk marks warn passersby to find another route.
◈ Damp brick sweats in the cold, a narrow gutter drips somewhere unseen, shadows pool thick between the buildings.
● **No single NPC** — passersby are wary, offering warnings but no help.
→ Test the bridge anyway (DC 13 Acrobatics). Ask locals for an alternate route. Investigate why the bridge was never repaired (DC 12 Investigation).
◆ The Council allocated repair funds for this bridge two years ago; the money never arrived at the site.
◇ They say the old bridge collapses each spring, but nobody has confirmed it — folks just stopped using it.
∞ If PCs report the missing funds: an investigation opens quietly. If ignored: the bridge finally gives way, injuring someone next month.

### 4. The Humming Wall

► Pilgrims gather at the temple's outer wall each evening, pressing their palms to a section of stone that hums faintly under their touch.
◈ Candle wax pools on the flagstones, incense curls low, murmured prayers overlap into a single droning hush.
● **Brother Amsel** — temple caretaker; wants the wall left undisturbed; will lie about what's inside it if pressed.
→ Touch the wall (DC 14 Arcana reveals a sealed presence). Question Brother Amsel (DC 13 Insight). Petition the high priest for access to temple records.
◆ Temple law forbids breaching consecrated walls without a synod's written consent, on pain of excommunication.
◇ They say the wall near the temple hums at midnight for no reason — Amsel won't say why, but he sleeps by it every night.
∞ If the wall is breached: whatever's sealed inside stirs, and the temple mobilizes to contain it. If left alone: the humming grows louder each season.

### 5. The Shack by the Docks

► A hooded figure works alone in a rented shack long after the docks have gone quiet for the night, hammer ringing steadily on hot iron.
◈ Down at the docks, sparks fountain from a hidden anvil, hammer ringing, molten iron hissing as it quenches in a bucket of dark water.
● **Torvin** — smuggler-blacksmith; wants to finish one more blade before dawn; will pay handsomely for silence.
→ Approach and ask what he's really forging (DC 12 Persuasion). Report the shack to the Guard. Buy a blade at a steep discount and leave.
◆ Forging without a Guild stamp is a hanging offense in this district.
◇ Torvin never sells at market price — ask what he's really smelting.
∞ If reported: the Guard raids the shack within a day. If left alone: Torvin becomes a reliable black-market weapon contact.

### 6. Old Ressa's Bad Catch

► A fishmonger's stall is besieged by flies despite the cold morning air, and the vendor won't meet anyone's eyes.
◈ The market stalls hum with haggling voices, canvas awnings snapping in the wind, baskets of overripe produce sweating in weak sunlight.
● **Old Ressa** — fishmonger; wants to unload a bad batch before the Guild inspector arrives; will lie about the catch's age.
→ Buy the fish anyway (a smuggled ring turns up wrapped in the guts). Report Ressa to the Guild. Walk away and let it go.
◆ Guild inspectors fine market vendors for spoiled goods, but they rarely inspect before noon.
◇ Ressa's been selling three-day catch as fresh since her husband died — everyone knows, nobody says.
∞ If reported: Ressa loses her stall within the week. If ignored: the ring's owner comes looking for it two days later.
"""


def write_fixture_file(tmpdir: str) -> str:
    path = os.path.join(tmpdir, "fixture-entries.md")
    Path(path).write_text(FIXTURE_MD, encoding="utf-8")
    return path


class ParseEntriesTests(unittest.TestCase):
    def test_parses_all_six_entries(self):
        entries = check_injection.parse_entries(FIXTURE_MD)
        self.assertEqual(len(entries), 6)

    def test_each_entry_has_seven_fields(self):
        entries = check_injection.parse_entries(FIXTURE_MD)
        for entry in entries:
            self.assertEqual(
                set(entry.fields.keys()), set(check_injection.FIELD_SYMBOLS)
            )


class CheckInjectionTests(unittest.TestCase):
    def setUp(self):
        self.entries = check_injection.parse_entries(FIXTURE_MD)

    def test_flags_six_word_shared_gossip_run(self):
        violations = check_injection.find_gossip_injections(self.entries)
        pairs = {
            frozenset((a.index, b.index)) for a, b, _shared in violations
        }
        self.assertIn(frozenset((1, 2)), pairs)

    def test_does_not_flag_three_word_overlap(self):
        violations = check_injection.find_gossip_injections(self.entries)
        pairs = {
            frozenset((a.index, b.index)) for a, b, _shared in violations
        }
        self.assertNotIn(frozenset((3, 4)), pairs)

    def test_only_the_engineered_pair_is_flagged(self):
        # Guards against accidental collisions elsewhere in the fixture.
        violations = check_injection.find_gossip_injections(self.entries)
        pairs = {
            frozenset((a.index, b.index)) for a, b, _shared in violations
        }
        self.assertEqual(pairs, {frozenset((1, 2))})

    def test_shared_phrase_is_at_least_six_words(self):
        violations = check_injection.find_gossip_injections(self.entries)
        for _a, _b, shared in violations:
            self.assertGreaterEqual(len(shared.split()), 6)

    def test_cli_exits_1_when_violation_found(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = write_fixture_file(tmpdir)
            exit_code = check_injection.main([path])
        self.assertEqual(exit_code, 1)

    def test_cli_exits_0_when_no_violation(self):
        clean_md = """### 1. A

◇ Rain falls steadily over the empty square tonight.

### 2. B

◇ A dog barks somewhere behind the tannery walls.
"""
        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, "clean.md")
            Path(path).write_text(clean_md, encoding="utf-8")
            exit_code = check_injection.main([path])
        self.assertEqual(exit_code, 0)


class CheckSensoryMatchTests(unittest.TestCase):
    def setUp(self):
        self.entries = check_injection.parse_entries(FIXTURE_MD)

    def test_flags_docks_entry_with_forge_sensory_content(self):
        mismatches = check_sensory_match.find_sensory_mismatches(self.entries)
        flagged_indices = {entry.index for entry, _location in mismatches}
        self.assertIn(5, flagged_indices)
        location_by_index = dict(
            (entry.index, location) for entry, location in mismatches
        )
        self.assertEqual(location_by_index[5], "docks")

    def test_does_not_flag_matching_market_entry(self):
        mismatches = check_sensory_match.find_sensory_mismatches(self.entries)
        flagged_indices = {entry.index for entry, _location in mismatches}
        self.assertNotIn(6, flagged_indices)

    def test_entries_with_no_recognized_location_are_ignored(self):
        # Entries 1-4 don't name a recognized location inside their ◈
        # field, so they must not appear in the mismatch list either
        # way (this check is advisory, not "no location = violation").
        mismatches = check_sensory_match.find_sensory_mismatches(self.entries)
        flagged_indices = {entry.index for entry, _location in mismatches}
        self.assertTrue(flagged_indices.issubset({5, 6}))

    def test_cli_always_exits_0_even_with_mismatches(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = write_fixture_file(tmpdir)
            exit_code = check_sensory_match.main([path])
        self.assertEqual(exit_code, 0)

    def test_lexicon_has_ten_locations_with_eight_to_twelve_words(self):
        lexicon = check_sensory_match.LOCATION_LEXICON
        self.assertEqual(len(lexicon), 10)
        for location, words in lexicon.items():
            self.assertGreaterEqual(len(words), 8, location)
            self.assertLessEqual(len(words), 12, location)


if __name__ == "__main__":
    unittest.main()
