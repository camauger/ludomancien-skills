---
name: name-revision
description: Revise AI-generated text to replace overused, generic fantasy names with creative alternatives. Use when reviewing any AI-generated content (stories, TTRPG material, character descriptions, worldbuilding) that contains character or place names. Triggers on requests to "revise names," "fix generic names," "replace AI names," or when the user indicates names feel repetitive or unoriginal.
---

# Name Revision Skill

Revise AI-generated text by replacing overused names with creative, distinctive alternatives.

## Core Problem

LLMs have predictable name preferences. The same names appear constantly across outputs: Seraphina, Lyra, Kira, Aldric, Theron, Shadowmere. These names signal "AI-generated" and break immersion.

## Revision Workflow

1. **Scan** the text for all proper nouns (character names, place names, faction names)
2. **Check** each name against `references/banned-names.md` — note which of
   the three levels it falls under (Interdit / À justifier / Fréquence
   surveillée; see that file's intro) and whether it's exempt as
   published canon
3. **Flag** accordingly: Interdit names always get replaced; À justifier
   names get flagged with a note asking for or stating the justification;
   Fréquence surveillée names are only flagged if a pattern emerges
   (repeats within the document, or several Level 3 names clustering
   together) — a single occurrence is not itself a problem
4. **Generate** replacements using techniques from `references/naming-patterns.md`
5. **Replace** consistently throughout the document
6. **Verify** no Interdit-level names remain and every À justifier name kept has a stated reason

## Replacement Rules

When generating replacement names:

- **Never** use a Level 1 — Interdit name from `references/banned-names.md`, even as a base
- Level 2 — À justifier names may be used, but state the justification when you do
- Level 3 — Fréquence surveillée names are fine individually; only avoid one if it would create a repetition pattern within the same document
- **Never** flag a name confirmed as published canon (see `references/banned-names.md`'s intro) — it is exempt from all three levels regardless of which one it would otherwise match
- **Never** use names ending in -ine, -ina, -ara, -yra, -iel, -ius for protagonists (overused suffixes), unless the name is an attested real-world name sourced via Technique 1 in `references/naming-patterns.md` (see that file's Nolwenn note for the worked example)
- **Avoid** names that "sound fantasy" in the generic sense (elvish-adjacent, soft consonants, excessive vowels)
- **Prefer** names with harder consonants, unexpected combinations, real-world etymological roots
- **Match** the cultural/linguistic feel of the setting if established
- **Maintain** gender coding if present in original (or explicitly note if neutralizing)

## Quick Reference: Red Flag Patterns

Names likely AI-generated if they:
- End in -phina, -sera, -lith, -wyn, -ael, -iel
- Start with Syl-, Lyr-, Cel-, Ser-, Ael-, Thal-
- Contain -shadow-, -moon-, -star-, -blade-, -storm-
- Sound like "Tolkien lite" or "YA fantasy protagonist"
- Could be a D&D 5e NPC from any official module

## Output Format

When revising, present changes as:

```
ORIGINAL → REPLACEMENT (rationale)
Seraphina → Maret (Breton origin, grounded)
Shadowmere → Kaltvass (Germanic compound, "cold-water")
```

Then provide the revised text with all replacements applied.

## Output Contract

This skill does not grade findings by severity or produce an overall
verdict — see `../../references/output-contract.md` for the plugin-wide
contract those skills follow. Each replacement is reported with its own
rationale instead.

## Reference Files

- `references/banned-names.md` — Comprehensive list of names to never use
- `references/naming-patterns.md` — Linguistic techniques for original names
