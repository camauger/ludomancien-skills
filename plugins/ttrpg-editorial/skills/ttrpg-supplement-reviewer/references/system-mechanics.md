# System Mechanics — Axis 2 Protocols

Reference for **Axis 2 — Mechanical Coherence**. Load the section
matching the supplement's declared or inferred system before evaluating.

**Scope note:** For **D&D 5e 2024 stat blocks**, this file does **not**
contain a validation protocol — that work is delegated to the sibling
skill `stat-block-validator` (see SKILL.md Axis 2 for the delegation
procedure). This file covers non-statblock mechanics for 5e 2024, and
the full mechanical protocol (stat blocks included, since no dedicated
validator exists for them yet) for every other system family.

---

## D&D 5e 2024

Delegate stat block validation to `stat-block-validator`; this file
only covers non-statblock mechanics (DCs, rest economy, treasure
placement).

Non-statblock checks that stay in this reviewer's scope:

- **DC calibration.** Flag if >50% of DCs in the document share the
  same value (the "DC 15 problem" — unified threshold, see
  `../../../references/output-contract.md`). Varied DCs across the
  document's CR/level range indicate intentional calibration rather than
  a default anchor.
- **Rest economy.** Do Short Rest / Long Rest resources (spell slots,
  recharge abilities, class features) match the pacing the product
  assumes (a one-shot with no rest opportunities but resources that
  need two Short Rests to shine is a pacing mismatch)?
- **Treasure placement.** Does treasure follow the 2024 DMG's
  by-tier guidance (Common/Uncommon at low tiers, Rare+ reserved for
  higher tiers), and is it placed where the narrative and encounter
  design actually deliver it (not just listed in an appendix)?

---

## D&D 5e 2014 (Legacy)

This section exists to support supplements written for or explicitly
declaring 2014 rules. Do not apply 2014 syntax or conventions outside
this labeled section.

- **Vocabulary edition-check.** Confirm the document consistently uses
  2014 terms ("race" rather than "species", alignment stated without
  a "Typically" qualifier) rather than drifting into 2024 phrasing
  mid-document.
- **Exhaustion table.** 2014 uses a single cumulative exhaustion table
  with different per-level effects than 2024's revised table — verify
  the document doesn't mix the two.
- **Class features and spell lists.** Verify features match 2014
  sourcebooks (no Weapon Mastery properties, no 2024-revised class
  features bleeding in).
- **Condition definitions.** 2014 condition text (e.g., Prone imposing
  disadvantage on ranged attacks against the prone creature) differs
  from 2024's revisions — verify the document's condition references
  match the edition it declares.
- **Multiclassing prerequisites.** Verify ability-score-minimum
  prerequisites match the 2014 multiclassing table.
- **DC calibration and rest economy.** Same checks as 5e 2024 above —
  these patterns are edition-agnostic.
- **Dual-compatibility products.** If the product declares dual 2014/
  2024 compatibility, this reviewer's Axis 2 "System version
  compatibility" check (see SKILL.md) already covers cross-edition
  conflicts — don't duplicate that logic here, just confirm this
  section's checks pass for the 2014-labeled portions.
- **Stat blocks.** No dedicated 2014 validator exists yet; validate
  arithmetic (modifiers, saves, attacks, AC, HP) using the same core
  formulas as 2024 (they are unchanged), but check vocabulary and CR
  table against the 2014 DMG rather than the 2024 DMG.

---

## Pathfinder 2e

- **Three-action economy.** Verify actions declared per turn respect
  PF2e's three-action structure, not a D&D-style action/bonus action
  split.
- **Proficiency math.** DC and bonus math should use
  `level + proficiency rank (Untrained 0 / Trained +2 / Expert +4 /
  Master +6 / Legendary +8) + ability mod`, not a flat D&D-style
  proficiency bonus.
- **Degrees of success.** Every check and save should resolve through
  the four-tier ladder (critical success / success / failure / critical
  failure). Flag text that only describes a binary pass/fail.
- **Creature math.** Validate attack bonus, AC, saves, and HP against
  PF2e's per-level creature-building benchmarks, not D&D CR tables.
- **Numeric conditions.** PF2e conditions often carry a severity value
  (e.g., "Frightened 1") — verify the number is present where the
  condition requires one.
- **Trait tags.** Verify abilities carry the trait tags PF2e requires
  (e.g., `[rare]`, `[uncommon]`, `[magical]`, `[attack]`) where
  applicable.
- **Focus Point economy.** If the product uses focus spells, verify the
  Focus Pool size and refocus rules are stated and consistent.

---

## OSR (B/X + OSE, generic old-school)

- **AC convention.** Confirm the product commits to one convention
  (classic descending AC or OSE's ascending option) and stays
  consistent throughout — flag any mixed usage.
- **Hit dice by class/level.** Verify HD progression and HP rolls match
  the declared class table, not a CR-based formula.
- **Saving throw categories.** Classic B/X uses five categories (Death
  Ray/Poison, Wands, Paralysis/Stone, Breath, Spells) rather than
  ability-based saves — verify category assignment fits the effect
  being resisted.
- **Reaction and morale.** Verify monster entries include reaction and
  morale guidance (2d6 reaction rolls, morale scores) where the
  system convention expects them.
- **Encumbrance / light economy.** A hallmark OSR resource layer (slots
  or weight, torches/lantern turns) — verify it's tracked if the
  product depends on dungeon-crawl pacing.
- **XP convention.** Verify the product declares and consistently uses
  one XP source (XP-for-gold vs. XP-for-monster-defeated), not a
  silent mix of both.
- **Race-as-class (if used).** If the product uses the classic
  race-as-class convention (Dwarf, Elf, Halfling as classes), verify
  it's applied consistently rather than mixed with a race/class split.

---

## Narrative (PbtA / FitD / Fate)

- **Move structure (PbtA).** Verify each move states a clear trigger
  and resolves through the appropriate outcome tiers (typically a
  10+/7-9/6- structure, or the product's stated equivalent).
- **Position and effect (FitD).** Verify action rolls state position
  (Controlled/Risky/Desperate) and effect (Limited/Standard/Great)
  where tension is meant to matter, and that clocks referenced in the
  text have a stated number of segments.
- **Playbook vs. basic moves.** Verify a playbook-specific move doesn't
  silently duplicate a basic/universal move without meaningful
  differentiation.
- **Fortune mechanics.** Verify dice pools, clocks, and stress/harm
  tracks are internally consistent (a clock referenced as filling by
  a stated amount per trigger should match the clock's declared
  segment count).
- **GM-facing guidance.** Verify the product provides GM moves/
  principles distinct from player-facing moves — a common gap when
  porting structure from a D&D-style GM-omniscient design.
- **No D&D vocabulary bleed.** Flag stray D&D terms (AC, HP, saving
  throw, CR) that weren't an intentional, explained adaptation.
