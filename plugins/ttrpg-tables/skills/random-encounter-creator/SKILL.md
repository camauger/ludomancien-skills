---
name: random-encounter-creator
description: DEPRECATED — superseded by urban-d100-encounters (same plugin), kept one MINOR release for compatibility. Do not trigger for new work; route to urban-d100-encounters. This skill generated d100-d1000 random encounter tables for dark fantasy cities across a six-category taxonomy (Social, Danger, Mystery, Horror, Environmental, Event); all of its references and its generation script have been repatriated to urban-d100-encounters, which uses an 11-theme taxonomy and named NPCs.
status: deprecated
---

# Random Encounter Creator (Deprecated)

**This skill is deprecated.** It has been fused into `urban-d100-encounters`,
which is the surviving skill for all random encounter table generation in
this plugin.

- Its two reference files (`variety-pools.md`, `encounter-templates.md`)
  and its Python batch-generation script (`generate_encounters.py`) now
  live under `urban-d100-encounters/references/` and
  `urban-d100-encounters/scripts/`.
- The old 6-category taxonomy (Social, Danger, Mystery, Horror,
  Environmental, Event) maps onto `urban-d100-encounters`'s 11-theme
  taxonomy via the correspondence table at the top of
  `urban-d100-encounters/references/encounter-templates.md`.
- The old "never use proper nouns" rule is superseded: named NPCs are
  canon in `urban-d100-encounters` (seven-field format, ● field).

**Do not trigger this skill for new work.** Route any request for random
encounter tables, city event generators, or urban dark-fantasy
atmospheric content to `urban-d100-encounters` instead.

This file is kept for one MINOR release for backward compatibility with
any existing references to this skill name, and will be removed at the
next MAJOR version — see CHANGELOG.
