# D&D 5e 2024 Shared Baseline

Single source of truth for the mechanics that recur across every skill
in this plugin: conditions, damage types, recharge/resource patterns,
the CR → XP → PB table, and the Monster Manual 2024 stat block layout.

**Rule:** any reference file in this plugin that needs one of these
definitions points here instead of restating it. If a local file's
text ever contradicts this baseline, this baseline wins — file a
correction against the local text, don't fork the definition.

This file is D&D 2024 rules only (PHB 2024 / DMG 2024 / MM 2024
conventions). It does not cover system-specific homebrew balance
advice (CR budgeting, spell scaling, feat bricks, etc.) — that stays
in each skill's own references, which apply these definitions rather
than redefine them.

---

## 1. Conditions (PHB 2024)

One-line mechanical effect each. For the full rules text (stacking,
removal, interaction with other conditions), consult the PHB 2024
Appendix — this is the working summary, not a substitute for it.

| Condition | Effect |
|---|---|
| **Blinded** | Can't see; automatically fails any check that requires sight; attack rolls against it have Advantage, its attack rolls have Disadvantage. |
| **Charmed** | Can't attack the charmer or target it with harmful abilities or magical effects; the charmer has Advantage on social checks against it. |
| **Deafened** | Can't hear; automatically fails any check that requires hearing. |
| **Exhaustion** | Leveled (1–6), cumulative; each level imposes a −2 penalty to D20 Tests (attack rolls, ability checks, saving throws) per the 2024 single-track model. Level 6 exhaustion = death. Removed one level at a time, normally via a Long Rest with food and drink. |
| **Frightened** | Disadvantage on ability checks and attack rolls while the source of fear is within line of sight; can't willingly move closer to that source. |
| **Grappled** | Speed becomes 0 and can't benefit from any bonus to Speed; ends if the grappler is Incapacitated or if the creature is moved out of the grappler's reach. |
| **Incapacitated** | Can't take any action, Bonus Action, or Reaction, and can't speak. Any Concentration it has is broken. Has Disadvantage on Initiative rolls. Can still move (2024 clarification — the restriction is on actions and speech, not movement). |
| **Invisible** | Impossible to see without special sense; heavily obscured for Hide purposes; attack rolls against it have Disadvantage, its attack rolls have Advantage. |
| **Paralyzed** | Incapacitated; can't move or speak; automatically fails Strength and Dexterity saving throws; attack rolls against it have Advantage; any hit from within 5 feet is a Critical Hit. |
| **Petrified** | Transformed, along with any nonmagical objects it's wearing/carrying, into a solid substance (usually stone); Incapacitated; can't move or speak; unaware of its surroundings; attack rolls against it have Advantage; automatically fails Strength and Dexterity saving throws; has Resistance to all damage; immune to Poison and Disease (existing poison/disease is suspended, not cured). |
| **Poisoned** | Disadvantage on attack rolls and ability checks. |
| **Prone** | Disadvantage on attack rolls; an attack roll against it has Advantage if the attacker is within 5 feet of it, and Disadvantage otherwise — proximity-based, not melee-vs-ranged; must spend half its Speed to stand up, ending the condition. |
| **Restrained** | Speed becomes 0 and can't benefit from any bonus to Speed; attack rolls against it have Advantage, its own attack rolls have Disadvantage; Disadvantage on Dexterity saving throws. |
| **Stunned** | Incapacitated; can't move; can speak only falteringly; automatically fails Strength and Dexterity saving throws; attack rolls against it have Advantage. |
| **Unconscious** | Incapacitated; can't move or speak; unaware of its surroundings; drops whatever it's holding and falls Prone; automatically fails Strength and Dexterity saving throws; attack rolls against it have Advantage; any hit from within 5 feet is a Critical Hit. |

---

## 2. Damage Types (PHB 2024)

| Type | One-line character |
|---|---|
| **Acid** | Corrosive; dissolves flesh and material on contact. |
| **Bludgeoning** | Blunt-force impact — hammers, falling, constriction. |
| **Cold** | Freezing; can numb, slow, or shatter. |
| **Fire** | Burning; ignites flammable objects it touches. |
| **Force** | Pure magical energy; the "unresisted" damage type — nothing is naturally resistant or immune to it. |
| **Lightning** | Electrical discharge. |
| **Necrotic** | Withering death-energy; can wither flesh or drain life. |
| **Piercing** | Puncturing or impaling — arrows, bites, spears. |
| **Poison** | Toxins and venom; organic, biological. |
| **Psychic** | Mental assault; bypasses physical defenses. |
| **Radiant** | Divine or positive energy; especially potent against Undead and Fiends. |
| **Slashing** | Cutting or shredding — swords, claws, axes. |
| **Thunder** | Concussive sound; can deafen or knock back. |

**Immunities line convention (2024):** damage immunities and condition
immunities are merged into one **Immunities** field on the stat block
(see Section 5) — there is no separate "Condition Immunities" line.

---

## 3. Recharge / Resource Patterns

Exactly one definition per pattern. Skills apply these to their own
domain (a monster's breath weapon, a magic item's daily power, a
feat's readiness trigger) but do not redefine the underlying semantics
locally.

### Recharge X–Y (die-roll recharge)

At the start of each of its turns, if the ability is currently
expended, the creature (or its controller) rolls a d6. On a roll that
falls within the stated range, the ability recharges and can be used
again. Until it recharges, the ability is unavailable.

- **Recharge 5–6** — 2 of 6 faces succeed, ~33% chance per roll.
  Statistically fires at least once in most combats; the standard
  "signature spike" pattern (dragon breath weapons and equivalents).
- **Recharge 6** — 1 of 6 faces succeeds, ~17% chance per roll.
  Reserved for rarer, higher-impact effects.

No roll is needed while the ability is still available — the roll
only happens once the ability has been used and is currently
unavailable.

### X/Day (e.g., 1/Day, 3/Day)

Usable a fixed number of times, resetting after a Long Rest unless the
text states otherwise (e.g., "recharges at dawn").

### Short Rest recharge

Usable once; regained after finishing a Short Rest (a Long Rest also
restores it, since a Long Rest is a superset of rest benefits).

### Long Rest recharge

Usable once; regained only after finishing a Long Rest. A Short Rest
does **not** restore it.

---

## 4. CR → XP → PB Table

The single CR-to-XP-to-Proficiency-Bonus table (DMG 2024; unchanged
from the 2014 conversion table). PB is always folded directly into the
CR line of a 2024 stat block (`**CR** [value] (XP [value]; PB +[value])`
— see Section 5).

| CR | XP | PB | CR | XP | PB |
|---|---|---|---|---|---|
| 0 | 10 | +2 | 16 | 15,000 | +5 |
| 1/8 | 25 | +2 | 17 | 18,000 | +6 |
| 1/4 | 50 | +2 | 18 | 20,000 | +6 |
| 1/2 | 100 | +2 | 19 | 22,000 | +6 |
| 1 | 200 | +2 | 20 | 25,000 | +6 |
| 2 | 450 | +2 | 21 | 33,000 | +7 |
| 3 | 700 | +2 | 22 | 41,000 | +7 |
| 4 | 1,100 | +2 | 23 | 50,000 | +7 |
| 5 | 1,800 | +3 | 24 | 62,000 | +7 |
| 6 | 2,300 | +3 | 25 | 75,000 | +8 |
| 7 | 2,900 | +3 | 26 | 90,000 | +8 |
| 8 | 3,900 | +3 | 27 | 105,000 | +8 |
| 9 | 5,000 | +4 | 28 | 120,000 | +8 |
| 10 | 5,900 | +4 | 29 | 135,000 | +9 |
| 11 | 7,200 | +4 | 30 | 155,000 | +9 |
| 12 | 8,400 | +4 | | | |
| 13 | 10,000 | +5 | | | |
| 14 | 11,500 | +5 | | | |
| 15 | 13,000 | +5 | | | |

**Encounter budgets are additive (2024 change).** The 2024 DMG drops
the 2014 "multiple monsters" XP multiplier — when totaling a
multi-creature encounter's XP budget against the party's daily/
encounter budget, sum each creature's XP directly. Do not apply a ×1.5
/ ×2 / ×2.5 group-size multiplier.

---

## 5. MM 2024 Stat Block Layout

Identical to the layout established in `monster-creator/SKILL.md`
(Task 3) — copied here faithfully as the shared reference, not a
variant.

The 2024 format differs from 2014 in four structural ways: saving
throws are folded into the ability table (no separate "Saving Throws"
line); damage immunities and immunities to conditions merge into a
single **Immunities** line — there is no separate "Condition Immunities" line; an **Initiative** line and an optional **Gear**
line are new; and the CR line always carries the integrated
proficiency bonus.

```markdown
**[Name]**
*[Size] [Type] ([tags]), [Alignment]*

**AC** [X]  **Initiative** +[X] ([10+X])
**HP** [X] ([formula])
**Speed** [X ft., other modes as relevant]

| Ability | Score | Mod | Save |
|---|---|---|---|
| STR | XX | +X | +X |
| DEX | XX | +X | +X |
| CON | XX | +X | +X |
| INT | XX | +X | +X |
| WIS | XX | +X | +X |
| CHA | XX | +X | +X |

**Skills** [list with bonuses] / **Vulnerabilities** [damage types] /
**Resistances** [damage types] /
**Immunities** [damage types, then conditions — one merged line] /
**Gear** [equipment carried, if any] / **Senses** [special senses,]
Passive Perception [value] / **Languages** [list, or "—"] /
**CR** [value] (XP [value]; PB +[value])

**Traits**
**[Trait Name].** [Description]
...

**Actions**
**Multiattack.** [Description]
**[Action Name].** *Melee Attack Roll:* +[X], reach [X] ft. *Hit:*
[Y] ([dice] + [mod]) [damage type] damage.
...

**Bonus Actions** (if any)
**[Action Name].** [Description]

**Reactions** (if any)
**[Reaction Name].** [Description]

**Legendary Actions** (CR 11+ if applicable)
[Costs X actions per turn description]
**[Action 1] (Costs X Actions).** [Description]
**[Action 2] (Costs X Actions).** [Description]
...
```

Only include a field line (**Skills**, **Vulnerabilities**,
**Resistances**, **Immunities**, **Gear**) when the creature actually
has something for it — never emit an empty field line.

**Save-based actions** use this syntax instead of an attack roll:

> **[Action Name].** *Constitution Saving Throw:* DC [X], [target].
> *Failure:* [effect]. *Success:* [effect, or "Half damage."]

**Forbidden 2014 syntax.** Never emit the following outside a section
explicitly labeled *Legacy*:
- `Melee Weapon Attack:` — the 2024 phrase is `Melee Attack Roll:`
- `Saving Throws` as a separate stat block line — 2024 folds saves
  into the ability table's **Save** column
- `Condition Immunities` as a line separate from damage immunities (legacy 2014 syntax)
  — 2024 merges both into a single **Immunities** line
- `Challenge X (Y XP)` without an integrated proficiency bonus — 2024
  always appends `; PB +X` to the **CR** line

---

## 6. 2024 Deltas (what changed from 2014)

The recurring "gotchas" that homebrew content drifts on. When in
doubt, this list wins over 2014-era muscle memory.

- **Surprise.** There is no more surprise round. A surprised creature
  instead has **Disadvantage on its initiative roll**.
- **Drinking a potion** is a **Bonus Action** (2014 required a full
  Action).
- **Lair actions and regional effects.** The 2024 Monster Manual
  dropped both — no CR 5+ entry in the 2024 corpus has either. They
  remain usable only as an explicitly labeled **Legacy, opt-in**
  add-on, never default 2024 content.
- **Immunities.** Damage immunities and condition immunities are
  merged into a single **Immunities** line on the stat block (see
  Section 5) — there is no separate "Condition Immunities" line.
- **Encounter budgets are additive.** No group-size XP multiplier;
  sum each creature's XP directly (see Section 4).
- **Social interaction.** NPCs have one of three attitudes — Friendly,
  Indifferent, or Hostile — toward a given creature, and the
  **Influence** action (Persuasion / Deception / Intimidation, or an
  applicable skill) is used to shift that attitude or extract a
  request, replacing the looser 2014 reaction-roll framing.
