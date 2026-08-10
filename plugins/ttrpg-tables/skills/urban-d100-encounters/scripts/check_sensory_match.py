#!/usr/bin/env python3
"""Anti-tic check: flag ◈ (Sensory) fields that don't match the
location they name.

Implements rule P7 from SKILL.md section 7.6 ("Location/sensory
mismatch: match ◈ to the ► geography") as a mechanical, advisory
check: for each entry whose ◈ field names one of the recognized
locations in LOCATION_LEXICON, verify at least one of that location's
sensory-lexicon words appears somewhere in the entry's descriptive
fields (► Situation, ◈ Sensory, ◇ Gossip). If none do, warn — this
catches entries that name a place but only describe a different
one's sights, sounds, or smells (e.g. an entry that says "docks" but
whose sensory language is all forge — anvils, sparks, quenching).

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


def detect_location(entry: Entry) -> Optional[str]:
    """Return the recognized location keyword named in the entry's ◈
    field, or None if it doesn't name one of LOCATION_LEXICON's keys.

    Only the ◈ field is scanned to decide "which location is this
    entry claiming" — that is the field whose sensory content is under
    test, so a mismatch is meaningful only when ◈ itself asserts a
    place.
    """
    sensory_text = entry.field_text(FIELD_SENSORY)
    if not sensory_text:
        return None
    for location in LOCATION_LEXICON:
        if _contains_word(sensory_text, location):
            return location
    return None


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

    if not mismatches:
        print(
            f"check_sensory_match: OK - {len(entries)} entries scanned, "
            "no mismatches found."
        )
        return 0

    print(
        f"check_sensory_match: {len(mismatches)} possible mismatch(es) "
        f"found among {len(entries)} entries:"
    )
    for entry, location in mismatches:
        print(
            f'WARNING: {entry.name} names "{location}" but no '
            f"{location}-lexicon word found in its descriptive fields."
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
