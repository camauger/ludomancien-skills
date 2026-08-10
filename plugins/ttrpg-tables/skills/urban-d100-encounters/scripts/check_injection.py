#!/usr/bin/env python3
"""Anti-tic check: flag seven-field entries whose ◇ (Gossip) fields
share a long run of consecutive words.

Implements the mechanically-checkable slice of SKILL.md section 7.6,
rule P1 ("Pool exhaustion: never recycle a support field") for the ◇
field specifically — its stated hard limit is: "No ◇ gossip sentence
may share >5 words with any other ◇". This script treats that as "no
two ◇ fields may share a run of 6 or more consecutive words" (a word
n-gram of window size 6), which is what SKILL.md section 7.7 already
names this script for ("6+ word substring" leaked between fields).

Only the ◇ field is compared entry-to-entry. Cross-field injection of
► text into other fields (the rest of rule P2) is not checked here —
see SKILL.md section 7.6, P2 for that broader rule.

Usage:
    python check_injection.py entries.md

Exit code:
    0 - no violation found
    1 - at least one pair of entries shares a 6+ consecutive-word run
        in their ◇ fields
"""

import argparse
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Tuple

# Seven-field symbols, SKILL.md section 6.
FIELD_SITUATION = "►"  # ► SITUATION
FIELD_SENSORY = "◈"  # ◈ SENSORY
FIELD_NPC = "●"  # ● NPC
FIELD_HOOKS = "→"  # → HOOKS
FIELD_CITY_FACT = "◆"  # ◆ CITY FACT
FIELD_GOSSIP = "◇"  # ◇ GOSSIP
FIELD_RECURRENCE = "∞"  # ∞ RECURRENCE

FIELD_SYMBOLS = (
    FIELD_SITUATION,
    FIELD_SENSORY,
    FIELD_NPC,
    FIELD_HOOKS,
    FIELD_CITY_FACT,
    FIELD_GOSSIP,
    FIELD_RECURRENCE,
)

_FIELD_LINE_RE = re.compile(
    "^(" + "|".join(re.escape(s) for s in FIELD_SYMBOLS) + r")\s*(.*)$"
)
_HEADING_RE = re.compile(r"^#{1,6}\s+(.*)$")

GOSSIP_WINDOW = 6  # word n-gram window size; SKILL.md 7.6 hard limit is >5 shared words


@dataclass
class Entry:
    """One seven-field encounter entry parsed from a Markdown source."""

    name: str
    index: int
    fields: Dict[str, str] = field(default_factory=dict)

    def field_text(self, symbol: str) -> str:
        return self.fields.get(symbol, "")


def parse_entries(text: str) -> List[Entry]:
    """Parse seven-field entries out of a Markdown document.

    An entry starts at any Markdown heading line (one or more '#'
    followed by a space). Every subsequent line that begins with one
    of the seven field symbols (FIELD_SYMBOLS) is appended to that
    entry's field text; repeated lines for the same symbol are joined
    with a space (fields are single-line per SKILL.md section 6, but
    this tolerates soft-wrapped continuations). Entries with no
    recognized field lines are dropped — e.g. a document title heading
    that precedes the first real entry.
    """
    entries: List[Entry] = []
    current: Optional[Entry] = None
    for raw_line in text.splitlines():
        line = raw_line.rstrip()
        heading_match = _HEADING_RE.match(line)
        if heading_match:
            current = Entry(name=heading_match.group(1).strip(), index=len(entries) + 1)
            entries.append(current)
            continue
        field_match = _FIELD_LINE_RE.match(line)
        if field_match and current is not None:
            symbol, content = field_match.group(1), field_match.group(2).strip()
            if symbol in current.fields:
                current.fields[symbol] = f"{current.fields[symbol]} {content}".strip()
            else:
                current.fields[symbol] = content
    parsed = [e for e in entries if e.fields]
    # Re-index sequentially over kept entries only, so index reflects
    # entry order in the final list (dropped title headings don't
    # leave gaps).
    for new_index, entry in enumerate(parsed, start=1):
        entry.index = new_index
    return parsed


_WORD_CLEAN_RE = re.compile(r"[^\w'-]+", re.UNICODE)


def normalize_words(text: str) -> List[str]:
    """Lowercase and strip punctuation, returning the word sequence."""
    cleaned = _WORD_CLEAN_RE.sub(" ", text.lower())
    return [w for w in cleaned.split() if w]


def word_ngrams(words: List[str], n: int) -> List[Tuple[str, ...]]:
    if len(words) < n:
        return []
    return [tuple(words[i : i + n]) for i in range(len(words) - n + 1)]


def find_gossip_injections(
    entries: List[Entry], window: int = GOSSIP_WINDOW
) -> List[Tuple[Entry, Entry, str]]:
    """Return every pair of entries whose ◇ fields share a run of
    `window` or more consecutive words (case-insensitive, punctuation
    stripped). Each violating pair is reported once, with the first
    shared window found (in source order of the second entry's ◇
    field).
    """
    violations: List[Tuple[Entry, Entry, str]] = []
    gossip_words = [(e, normalize_words(e.field_text(FIELD_GOSSIP))) for e in entries]

    for i in range(len(gossip_words)):
        entry_a, words_a = gossip_words[i]
        grams_a = set(word_ngrams(words_a, window))
        if not grams_a:
            continue
        for j in range(i + 1, len(gossip_words)):
            entry_b, words_b = gossip_words[j]
            for gram in word_ngrams(words_b, window):
                if gram in grams_a:
                    violations.append((entry_a, entry_b, " ".join(gram)))
                    break
    return violations


def format_violation_report(
    violations: List[Tuple[Entry, Entry, str]], entry_count: int
) -> str:
    """Render `find_gossip_injections()`'s result as the report text
    printed by both this module's CLI and generate_encounters.py's
    post-generation wiring, so a format change only needs one edit.
    """
    if not violations:
        return (
            f"check_injection: OK - {entry_count} entries scanned, "
            "no shared 6+ word runs found."
        )
    lines = [
        f"check_injection: {len(violations)} violation(s) found among "
        f"{entry_count} entries:"
    ]
    for entry_a, entry_b, shared in violations:
        lines.append(f'{entry_a.name} ↔ {entry_b.name}: shared "{shared}"')
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    # Field symbols (►◈●→◆◇∞) and the ↔ separator below are outside
    # Windows' default console codepage (cp1252); reconfigure stdout to
    # UTF-8 so this doesn't crash with UnicodeEncodeError when run from
    # a plain Windows terminal. No-op on interpreters without
    # reconfigure() (Python <3.7) or streams that don't support it.
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

    parser = argparse.ArgumentParser(
        description=(
            "Flag entries whose ◇ (Gossip) fields share 6+ consecutive "
            "words (SKILL.md section 7.6, rule P1 hard limit)."
        )
    )
    parser.add_argument("path", help="Markdown file to scan")
    args = parser.parse_args(argv)

    text = Path(args.path).read_text(encoding="utf-8")
    entries = parse_entries(text)
    violations = find_gossip_injections(entries)

    print(format_violation_report(violations, len(entries)))
    return 1 if violations else 0


if __name__ == "__main__":
    sys.exit(main())
