#!/usr/bin/env python3
"""Anti-tic check: flag ◈ (Sensory) fields that don't match the
location they name.

Implements rule P7 from SKILL.md section 7.6 ("Location/sensory
mismatch: match ◈ to the ► geography") as a mechanical, advisory
check: for each entry whose geography is named — checking ◈ (Sensory)
first, then falling back to ► (Situation) if ◈ doesn't name a
recognized place — verify at least one of that location's
sensory-lexicon words appears somewhere in the entry's descriptive
fields (► Situation, ◈ Sensory, ◇ Gossip). If none do, warn.

This catches two shapes of the same defect: an entry whose ◈ itself
names a place but describes a different one's sights/sounds/smells
(e.g. ◈ says "docks" but every sensory word in it is forge — anvils,
sparks, quenching), and the classic P7 case described in SKILL.md's
own example: a ► that places the scene at the docks, with ◈ never
repeating the word "docks" but smelling of forge-smoke instead of
brine. Checking ◈ first means an entry that explicitly re-asserts its
own location in ◈ is still judged by what ◈ says, even if that
contradicts ►.

This check is advisory, unlike check_injection.py's hard fail: the
absence of a lexicon word does not prove a mismatch (an author may
legitimately use sensory language the lexicon doesn't happen to
list), so it always exits 0. Read the warnings and use judgment —
see SKILL.md section 7.7.

Usage:
    python check_sensory_match.py entries.md
"""

import argparse
import re
import sys
from pathlib import Path
from typing import List, Optional, Tuple

from check_injection import (
    FIELD_GOSSIP,
    FIELD_SENSORY,
    FIELD_SITUATION,
    Entry,
    parse_entries,
)

# 8-12 sensory words per recognized location (district/venue tags from
# SKILL.md section 5). Kept mutually distinct where practical so one
# location's words don't accidentally satisfy another's match.
LOCATION_LEXICON = {
    "docks": [
        "brine", "salt", "tide", "gulls", "rope", "tar", "pier",
        "hull", "barnacles", "nets", "timber", "creak",
    ],
    "market": [
        "haggling", "stalls", "spices", "crowd", "coin", "vendors",
        "baskets", "produce", "canvas", "awnings",
    ],
    "temple": [
        "incense", "candles", "chanting", "prayer", "hymn", "altar",
        "robes", "bells", "hush", "flagstones",
    ],
    "alley": [
        "shadow", "grime", "narrow", "puddle", "trash", "gutter",
        "brick", "cramped", "damp", "silence",
    ],
    "tavern": [
        "ale", "smoke", "laughter", "sawdust", "hearth", "stools",
        "spilled", "tankard", "fiddle", "crowded",
    ],
    "forge": [
        "anvil", "hammer", "sparks", "molten", "bellows", "coal",
        "quench", "clang", "smoulder", "cinders",
    ],
    "sewer": [
        "rot", "slime", "drip", "rats", "stench", "sludge", "echo",
        "filth", "murk", "runoff",
    ],
    "graveyard": [
        "moss", "headstones", "crows", "dirt", "fog", "epitaph",
        "roots", "cold", "decay", "wilted",
    ],
    "barracks": [
        "boots", "steel", "drill", "sweat", "orders", "leather",
        "armor", "shouting", "rows", "discipline",
    ],
    "brothel": [
        "perfume", "silk", "candlelight", "rouge", "velvet",
        "whispers", "musk", "curtains", "lace", "powder",
    ],
}

# Prose fields checked for lexicon words. ● (NPC) and → (Hooks) are
# excluded: they're name/mechanics-carrying, not sensory prose.
DESCRIPTIVE_FIELDS = (FIELD_SITUATION, FIELD_SENSORY, FIELD_GOSSIP)


def _contains_word(text: str, word: str) -> bool:
    return re.search(r"\b" + re.escape(word) + r"\b", text, re.IGNORECASE) is not None


def _find_location_in_text(text: str) -> Optional[str]:
    if not text:
        return None
    for location in LOCATION_LEXICON:
        if _contains_word(text, location):
            return location
    return None


def detect_location(entry: Entry) -> Optional[str]:
    """Return the recognized location keyword that names this entry's
    geography, or None if neither field names one of
    LOCATION_LEXICON's keys.

    Checks ◈ (Sensory) first — if ◈ itself asserts a place, that's
    what the mismatch check should judge it against, even if it
    contradicts ►. Falls back to ► (Situation) when ◈ doesn't name a
    recognized location: this is the classic P7 shape from SKILL.md
    section 7.6 ("if the ► takes place at the docks, the ◈ must smell
    of brine") — a scene whose location is established in ► and never
    repeated in ◈, whose sensory content should still match it.
    """
    return _find_location_in_text(entry.field_text(FIELD_SENSORY)) or _find_location_in_text(
        entry.field_text(FIELD_SITUATION)
    )


def descriptive_text(entry: Entry) -> str:
    return " ".join(
        entry.field_text(symbol) for symbol in DESCRIPTIVE_FIELDS if entry.field_text(symbol)
    )


def find_sensory_mismatches(entries: List[Entry]) -> List[Tuple[Entry, str]]:
    """Return (entry, location) pairs where the entry's ◈ field names
    a recognized location but none of that location's lexicon words
    appear anywhere in its descriptive fields (► ◈ ◇ combined).
    """
    mismatches: List[Tuple[Entry, str]] = []
    for entry in entries:
        location = detect_location(entry)
        if location is None:
            continue
        text = descriptive_text(entry)
        lexicon = LOCATION_LEXICON[location]
        if not any(_contains_word(text, word) for word in lexicon):
            mismatches.append((entry, location))
    return mismatches


def format_mismatch_report(mismatches: List[Tuple[Entry, str]], entry_count: int) -> str:
    """Render `find_sensory_mismatches()`'s result as the report text
    printed by both this module's CLI and generate_encounters.py's
    post-generation wiring, so a format change only needs one edit.
    """
    if not mismatches:
        return (
            f"check_sensory_match: OK - {entry_count} entries scanned, "
            "no mismatches found."
        )
    lines = [
        f"check_sensory_match: {len(mismatches)} possible mismatch(es) "
        f"found among {entry_count} entries:"
    ]
    for entry, location in mismatches:
        lines.append(
            f'WARNING: {entry.name} names "{location}" but no '
            f"{location}-lexicon word found in its descriptive fields."
        )
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    # See check_injection.main() for why: field symbols and this
    # script's own ◈ references fall outside cp1252, so reconfigure
    # stdout to UTF-8 to avoid crashing on a plain Windows terminal.
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

    parser = argparse.ArgumentParser(
        description=(
            "Warn about entries whose ◈ field names a location with no "
            "matching sensory-lexicon word in the entry's descriptive "
            "fields (SKILL.md section 7.6, rule P7). Advisory — exits 0."
        )
    )
    parser.add_argument("path", help="Markdown file to scan")
    args = parser.parse_args(argv)

    text = Path(args.path).read_text(encoding="utf-8")
    entries = parse_entries(text)
    mismatches = find_sensory_mismatches(entries)

    print(format_mismatch_report(mismatches, len(entries)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
