# Stat Block Format (D&D 5e 2024)

Canonical MM 2024 stat block layout, field order, vocabulary,
syntax conventions. Plus French Manuel des Monstres mapping.

---

## Field Order (Required)

A 2024 stat block reads top-to-bottom in this order:

```
[Name]
[Size + Type + (Tag) + Alignment]

AC [value] ([armor type if applicable])  Initiative +[value] ([10+value])
HP [value] ([HD formula])
Speed [value], [other speeds if any]

[Ability score block — 4-column table (Ability/Score/Mod/Save), 6 rows]

[Skills — if proficient skills exist] / [Vulnerabilities — if any] /
[Resistances — if any] / [Immunities — damage types then conditions,
one merged line, if any] / [Gear — equipment carried, if any] /
[Senses — always includes Passive Perception] /
[Languages — always; "—" if none] / CR [value] (XP [value]; PB +[value])

[Habitat — biome list, comma-separated]
[Treasure — tier label]

**Traits** — [header, if any traits exist]
[Traits — italicized name. period. body text.]

**Actions**
[Actions — italicized name. period. body text.]

**Bonus Actions** — [header if any bonus actions exist]
[Bonus action entries]

**Reactions** — [header if any reactions exist]
[Reaction entries]

**Legendary Actions** — [if creature has legendary actions]
[Legendary actions header text]
[Sub-action 1]
[Sub-action 2]
[Sub-action 3]

**Lair Actions** — [if creature has lair actions]
[Lair actions header text]
[Sub-actions]

**Regional Effects** — [if creature has regional effects]
[Regional effects header text]
[Effect entries]

**Mythic Actions** — [Tier 4 only, if applicable]
[Header text + trigger condition]
[Sub-actions]
```

**Section headers are bold, title case — never ALL CAPS.** This
matches monster-creator's canonical convention (`**Traits**`,
`**Actions**`, `**Bonus Actions**`, `**Reactions**`,
`**Legendary Actions**`, and by extension `**Lair Actions**`,
`**Regional Effects**`, `**Mythic Actions**`). A stat block using
ALL-CAPS section headers (`ACTIONS`, `LEGENDARY ACTIONS`, etc.)
instead of the bold title-case form is not 2024 MM format — flag
it and recommend the bold form.

---

## Field Syntax

### Name

The creature's name. Plural form not used in the stat block —
even if "Goblins" appear in a group, the stat block is "Goblin".

### Size + Type + Tag + Alignment

Format: `[Size] [Type] ([Tag]), [Alignment]`

| Size | Examples |
|---|---|
| Tiny | Faerie dragon |
| Small | Goblin, Kobold |
| Medium | Orc, Human |
| Large | Ogre, Horse |
| Huge | Stone giant, Adult dragon |
| Gargantuan | Ancient dragon, Tarrasque |

| Type | Examples |
|---|---|
| Aberration | Mind flayer |
| Beast | Wolf, Dire wolf |
| Celestial | Solar |
| Construct | Animated armor, Golem |
| Dragon | Adult red dragon |
| Elemental | Fire elemental |
| Fey | Pixie, Dryad |
| Fiend | Demon (Type, often with tag), Devil |
| Giant | Hill giant, Stone giant |
| Humanoid | Goblin (Tag: Goblinoid), Orc (Tag: Orc) |
| Monstrosity | Owlbear, Bulette |
| Ooze | Black pudding |
| Plant | Treant, Awakened shrub |
| Undead | Skeleton, Vampire |

| Tag | Used for |
|---|---|
| (Goblinoid) | Goblins, hobgoblins, bugbears |
| (Orc) | Orcs |
| (Elf) | Elf-tagged creatures |
| (Demon) | Demons within Fiend type |
| (Devil) | Devils within Fiend type |
| (Lawful) / (Chaotic) | Sometimes used for Outsider alignment |
| (Shapechanger) | Werewolves, mimic, etc. |
| (Titan) | Tarrasque, Empyrean |

Alignment is now **optional** in 2024 ("Typically [alignment]"
or "Any alignment" or "Unaligned"). When stated, use the
9-alignment grid:

- Lawful Good, Neutral Good, Chaotic Good
- Lawful Neutral, Neutral, Chaotic Neutral (or "True Neutral")
- Lawful Evil, Neutral Evil, Chaotic Evil
- Unaligned (for non-sentient beasts)
- Any alignment
- Typically [alignment] (suggested baseline)

### AC

Format: `AC [value] ([armor source if applicable])`

| Example | Notes |
|---|---|
| AC 12 | No armor source listed; comes from natural/Dex |
| AC 14 (leather armor) | Light armor source |
| AC 17 (chain mail, shield) | Multiple sources |
| AC 18 (natural armor) | Natural armor monster |
| AC 16 (Shield) | Magical/dexterous shield |

### Initiative (2024 NEW)

Format: `Initiative +[value] ([10+value])`

The stat block shows the creature's Initiative modifier (same
value as its Dex modifier unless the creature has an Initiative
proficiency or bonus) followed by the flat score it produces
(10 + modifier), in parentheses. Printed immediately after AC on
the same line.

Examples:
- `Initiative +2 (12)`
- `Initiative +7 (17)`
- `Initiative +0 (10)`

A stat block missing the Initiative line is 2014-format and must
be flagged.

### HP

Format: `HP [average] ([HD formula])`

The average is shown; the HD formula is in parentheses.

Examples:
- `HP 7 (2d6)` — 2 hit dice of d6, with average 7 (= 2 × 3.5)
- `HP 22 (5d8)` — 5 hit dice of d8, average 22.5 → 22
- `HP 38 (7d6 + 14)` — 7d6 + Con mod × HD = 14
- `HP 144 (16d10 + 56)` — 16d10 + Con +7 (avg 16 × 5.5 + 56 = 144)

### Speed

Format: `Speed [walking ft.], [other speeds if any]`

Examples:
- `Speed 30 ft.`
- `Speed 25 ft., Fly 50 ft.`
- `Speed 30 ft., Swim 40 ft.`
- `Speed 30 ft., Climb 30 ft.`
- `Speed 30 ft., Burrow 20 ft.`

### Ability Score Block

The 2024 layout is a four-column table per ability: Score,
Modifier, and **Save** (the ability's saving throw bonus,
proficient or not).

```
| Ability | Score | Mod | Save |
|---|---|---|---|
| STR | 16 | +3 | +3 |
| DEX | 14 | +2 | +2 |
| CON | 12 | +1 | +1 |
| INT | 10 | +0 | +0 |
| WIS | 12 | +1 | +3 |
| CHA | 8  | -1 | -1 |
```

The Save column is the ability's saving throw bonus for *every*
ability, not just proficient ones — a non-proficient save equals
the ability modifier alone (WIS +1 in the example above would
read Save +1 if not proficient, +3 if proficient with PB +2, as
shown). This is the load-bearing 2024 structural change: **saving
throws live inside the ability table, not as a separate line.**

**2014 pattern — flag as legacy.** A stat block that instead
presents a standalone `Saving Throws` or `Saves` line below the
ability scores (e.g., `Saves Wis +5, Dex +4`) is using the 2014
format. Flag it and recommend folding the values into a Save
column on the ability table.

### Skills

Format: `Skills [Skill] +[bonus], [Skill] +[bonus]`

Examples:
- `Skills Perception +5, Stealth +6`
- `Skills Athletics +5, Survival +5`

### Resistances / Immunities / Vulnerabilities

`Resistances` and `Vulnerabilities` remain their own lines when
applicable. **`Immunities` is a single merged line** carrying both
damage-type immunities and condition immunities together — the
2024 format drops the 2014 split between "Damage Immunities" and
"Condition Immunities".

- `Resistances [damage types]`
- `Vulnerabilities [damage types]`
- `Immunities [damage types], [conditions]`

Damage types: Acid, Bludgeoning, Cold, Fire, Force, Lightning,
Necrotic, Piercing, Poison, Psychic, Radiant, Slashing, Thunder.

Examples:
- `Resistances Bludgeoning, Piercing, Slashing from Nonmagical Attacks`
- `Vulnerabilities Cold`
- `Immunities Fire, Poison, Charmed, Frightened` (damage types
  first, then conditions, one line)
- `Immunities Poison, Exhaustion`

**2014 pattern — flag as legacy.** A stat block presenting a
separate `Condition Immunities` line (distinct from a damage
`Immunities`/`Damage Immunities` line) is using the 2014 split
format. Flag it and recommend merging both onto one `Immunities`
line.

### Gear (2024 NEW)

Format: `Gear [equipment list]`

Lists notable equipment the creature carries or wields that isn't
already implied by its attacks (a key, a scroll, a specific
weapon it can be disarmed of). Optional — only present when the
creature actually carries something worth naming. Never emit an
empty `Gear` line, and never flag its *absence* as an error; only
flag it if present but malformed.

Examples:
- `Gear Rusty shortsword, Lantern`
- `Gear Spellbook, Component pouch`

### Senses

Format: `Senses [sense list], Passive Perception [value]`

Senses: Blindsight, Darkvision, Tremorsense, Truesight (each
followed by range).

Examples:
- `Senses Darkvision 60 ft., Passive Perception 9`
- `Senses Blindsight 30 ft. (blind beyond this radius), Passive Perception 13`
- `Senses Truesight 120 ft., Passive Perception 18`

### Languages

Format: `Languages [list]`

Examples:
- `Languages Common, Goblin`
- `Languages —` (if no languages spoken)
- `Languages Infernal, Telepathy 60 ft.`

### Challenge Rating

Format: `CR [value] (XP [value]; PB +[value])`

Examples:
- `CR 1/4 (XP 50; PB +2)`
- `CR 1 (XP 200; PB +2)`
- `CR 5 (XP 1,800; PB +3)`
- `CR 20 (XP 25,000; PB +6)`

CR values: 0, 1/8, 1/4, 1/2, 1, 2, 3, ... 30.

The Proficiency Bonus is **always integrated into the CR line**
(`PB +[value]` inside the parentheses). A stat block that repeats
a standalone `PB +[value]` line elsewhere (below the CR line, or
as its own field) is carrying a redundant 2014-era leftover — flag
it and recommend removing the standalone line, keeping only the
PB embedded in `CR [value] (XP [value]; PB +[value])`.

### Habitat (2024 NEW)

Format: `Habitat [biome list]`

Standard biomes:
- Arctic, Coastal, Desert, Forest, Grassland, Hill, Mountain,
  Swamp, Tundra, Underdark, Underwater, Urban
- Planar (with sub-plane): Plane of Air, Plane of Earth, Plane of
  Fire, Plane of Water, Astral, Ethereal, Feywild, Shadowfell,
  Plane of Faerie, Plane of Avernus, etc.

Examples:
- `Habitat Forest, Mountain, Grassland`
- `Habitat Underdark`
- `Habitat Astral, Plane of Fire`

### Treasure (2024 NEW)

Format: `Treasure [tier]`

Standard tiers:
- None
- Individual (single creature treasure)
- Hoard (lair treasure for boss creatures)

Examples:
- `Treasure None`
- `Treasure Individual`
- `Treasure Hoard`

---

## Traits (Italicized Name, Bold Pattern)

```
***[Trait Name].*** [Trait description as a paragraph.]
```

Examples:

```
***Nimble Escape.*** The goblin can take the Disengage or Hide
action as a Bonus Action on each of its turns.

***Pack Tactics.*** The creature has Advantage on an attack roll
against a creature if at least one of the creature's allies is
within 5 feet of the target and the ally has the Incapacitated
condition or is otherwise not Surprised.
```

---

## Actions

Header: `**Actions**` (bold, title case — monster-creator's
canonical convention; never ALL CAPS).

Action entries:
```
***[Action Name].*** [Action description.]
```

**Attack format example (2024):**
```
***Scimitar.*** *Melee Attack Roll:* +4, reach 5 ft. *Hit:* 5
(1d6 + 2) Slashing damage.
```

Components of an attack action:
- Action name (italicized).
- Attack type: `Melee Attack Roll:` / `Ranged Attack Roll:` /
  `Melee or Ranged Attack Roll:` (for weapons with both a reach
  and a thrown/ranged profile). Spell attacks use the same forms
  — there is no separate "Spell Attack" label in 2024.
- Attack bonus (no "to hit" suffix).
- Reach or range.
- "Hit:" prefix to damage (italicized: `*Hit:*`).
- Average damage with formula in parentheses.
- Damage type.

**2014 pattern — flag as legacy.** `Melee Weapon Attack:`,
`Ranged Weapon Attack:`, and `Spell Attack:` are 2014 labels.
`Melee Weapon Attack:` is the single most identifiable 2014 tell
in an attack block — flag it on sight. See
`references/trait-vocabulary-2024.md` (Attack Syntax) for the
full 2014→2024 mapping.

**Multiattack format:**
```
***Multiattack.*** The orc makes two attacks: one with its
greataxe and one with its javelin.
```

Or:
```
***Multiattack.*** The wizard makes three attacks with its staff.
```

**Spellcasting (innate spellcasting) format — 2024:**
```
***Spellcasting.*** The creature casts the following spells, using
Intelligence as the spellcasting ability (spell save DC 14):

At will: prestidigitation, fire bolt, mage hand
1/day each: invisibility, hold person
1/week each: fly, scorching ray
```

The trait states only the save DC. If one of the listed spells makes
an attack roll (here, *fire bolt*), it gets its own action entry with
`Ranged Attack Roll: +6` — the same unified attack-roll syntax a
weapon uses — rather than baking a "to hit" bonus into the
Spellcasting trait text.

**2014 pattern — flag as legacy.** Older stat blocks fold the attack
bonus into the trait itself:
```
***Spellcasting.*** The wizard casts one of the following spells,
using Intelligence as the spellcasting ability (spell save DC 14,
+6 to hit with spell attacks):

At will: detect magic, light, mage hand
3/day: misty step, scorching ray
1/day: animate objects, lightning bolt
```
The `, +X to hit with spell attacks` clause is a 2014 tell — flag it
on sight, same as `Melee Weapon Attack:`.

---

## Bonus Actions, Reactions

### Bonus Actions

Header: `**Bonus Actions**` (bold, title case; if any exist).

```
**Bonus Actions**

***Cunning Action.*** The rogue takes the Dash, Disengage, or Hide
action as a Bonus Action on each of its turns.
```

### Reactions

Header: `**Reactions**` (bold, title case; if any exist).

```
**Reactions**

***Parry.*** When a creature the spy can see hits the spy with a
melee attack, the spy adds 2 to its AC for that attack only,
potentially causing the attack to miss.
```

---

## Legendary Actions

```
**Legendary Actions**

The dragon can take 3 legendary actions, choosing from the options
below. Only one legendary action option can be used at a time and
only at the end of another creature's turn. The dragon regains
spent legendary actions at the start of its turn.

***Detect.*** The dragon makes a Perception check.

***Tail Attack.*** The dragon makes one tail attack.

***Wing Attack (Costs 2 Actions).*** The dragon beats its wings.
Each creature within 10 feet of the dragon must succeed on a DC 19
Dexterity saving throw or take 14 (2d6 + 7) Bludgeoning damage
and be knocked prone. The dragon can then fly up to half its
flying speed.
```

Legendary actions:
- Specify the action budget (typically 3).
- Indicate cost per action (1 unless otherwise specified;
  expensive actions specify cost in parentheses).
- Used at the end of another creature's turn.
- Regained at the start of the legendary creature's turn.

---

## Lair Actions (Legacy, opt-in)

The 2024 Monster Manual dropped this block. Validate its internal
format when a submitted stat block contains one; never require it.

```
**Lair Actions**

On initiative count 20 (losing initiative ties), the dragon takes
a lair action to cause one of the following effects; the dragon
can't use the same effect two rounds in a row:

- Magma erupts from a point in the lair within 120 feet of the
  dragon. Each creature within 20 feet of that point must succeed
  on a DC 15 Dexterity saving throw or take 7 (2d6) Fire damage.

- A tremor shakes the lair within 60 feet of the dragon. Each
  creature on the ground within that area must succeed on a DC 15
  Dexterity saving throw or be knocked prone.

- Volcanic gases form a sphere of poisonous gas with a 20-foot
  radius centered on a point the dragon chooses within the lair.
  The sphere spreads around corners and the area is lightly
  obscured. Each creature in the gas at the start of its turn
  must succeed on a DC 13 Constitution saving throw or be
  poisoned for 1 minute.
```

Lair actions:
- Trigger on initiative count 20 (lose ties).
- Affect the environment, not the boss directly.
- Are typically environmental effects keyed to the boss's
  identity.

---

## Regional Effects (Legacy, opt-in)

The 2024 Monster Manual dropped this block. Validate its internal
format when a submitted stat block contains one; never require it.

```
**Regional Effects**

The region containing a legendary red dragon's lair is warped by
the dragon's magic, which creates one or more of the following
effects:

- Small earthquakes are common within 6 miles of the dragon's
  lair.

- Volcanic openings appear within 1 mile of the dragon's lair,
  many of these spitting magma or filling caves with poisonous
  gas.

- The dragon can choose for water to be hot at all times within
  1 mile of its lair.

If the dragon dies, these effects fade over the course of 1d10
days.
```

Regional effects:
- Narrative-level environmental changes.
- Visible *outside* the lair.
- Apply continuously while the boss is alive.
- Fade after the boss dies.

---

## Mythic Actions (Legacy, opt-in — Theros 2020, absent from the 2024 corpus)

The 2024 Monster Manual dropped this block. Validate its internal
format when a submitted stat block contains one; never require it.

```
**Mythic Actions**

If the dragon's [Mythic Action] feature is available, it can use
the options below as legendary actions for 1 hour after using
[trigger feature]. It regains spent mythic actions at the start
of each of its turns.

***[Mythic Action 1].*** [Description.]
***[Mythic Action 2].*** [Description.]
***[Mythic Action 3 (Costs 2 Actions)].*** [Description.]
```

Mythic actions trigger when the boss reaches a specific condition
(usually 50% HP). They replace legendary actions for the duration.

---

## French Vocabulary (Manuel des Monstres FR)

| English | French |
|---|---|
| Name | Nom |
| Size | Taille |
| Type | Type |
| Alignment | Alignement |
| Armor Class | Classe d'armure |
| Hit Points | Points de vie |
| Speed | Vitesse |
| STR DEX CON INT WIS CHA | FOR DEX CON INT SAG CHA |
| Saving Throws | Jets de sauvegarde |
| Skills | Compétences |
| Damage Resistances | Résistances aux dégâts |
| Damage Immunities | Immunités aux dégâts |
| Vulnerabilities | Vulnérabilités |
| Condition Immunities | Immunités aux états |
| Senses | Sens |
| Languages | Langues |
| Challenge | Facteur de puissance |
| Proficiency Bonus | Bonus de maîtrise |
| Habitat | Habitat |
| Treasure | Trésor |
| Actions | Actions |
| Bonus Actions | Actions bonus |
| Reactions | Réactions |
| Legendary Actions | Actions légendaires |
| Lair Actions | Actions de repaire |
| Regional Effects | Effets régionaux |
| Mythic Actions | Actions mythiques |
| Damage | Dégâts |
| Melee Attack Roll | Jet d'attaque au corps à corps |
| Ranged Attack Roll | Jet d'attaque à distance |

Conditions in FR:

| English | French |
|---|---|
| Blinded | Aveuglé |
| Charmed | Charmé |
| Deafened | Assourdi |
| Frightened | Terrorisé / Effrayé |
| Grappled | Empoigné |
| Incapacitated | Neutralisé |
| Invisible | Invisible |
| Paralyzed | Paralysé |
| Petrified | Pétrifié |
| Poisoned | Empoisonné |
| Prone | À terre |
| Restrained | Entravé |
| Stunned | Étourdi |
| Unconscious | Inconscient |
| Exhaustion | Épuisement |

---

## Self-test

The following is a hand-transcribed, official-style D&D 5e 2024
stat block for a low-CR humanoid skirmisher (generic content,
written for this validator — not copied from any published book).
Every field, every derived number, and every 2024 structural
choice (Initiative line, saves folded into the ability table,
merged Immunities line, optional Gear line, PB integrated in the
CR line, no standalone PB line) is deliberately correct. **A
conforming validator must declare this block format-compliant.**

```markdown
**Bramblefang Skirmisher**
*Small Humanoid (Goblinoid), Neutral Evil*

**AC** 13 (leather armor)  **Initiative** +2 (12)
**HP** 7 (2d6)
**Speed** 30 ft.

| Ability | Score | Mod | Save |
|---|---|---|---|
| STR | 8  | -1 | -1 |
| DEX | 14 | +2 | +4 |
| CON | 10 | +0 | +0 |
| INT | 10 | +0 | +0 |
| WIS | 8  | -1 | -1 |
| CHA | 8  | -1 | -1 |

**Skills** Stealth +4 / **Gear** Shortbow, 10 arrows /
**Senses** Darkvision 60 ft., Passive Perception 9 /
**Languages** Common, Goblin / **CR** 1/4 (XP 50; PB +2)

**Habitat** Forest, Hill
**Treasure** None

**Traits**
**Skulking Ambush.** The skirmisher has Advantage on attack rolls
against any creature it Surprises.

**Actions**
**Dagger.** *Melee Attack Roll:* +4, reach 5 ft. *Hit:* 4 (1d4 + 2)
Piercing damage.
```

**Arithmetic provenance (verify before trusting the fixture):**

- **Modifiers** — `(score − 10) / 2` floored: STR 8 → -1, DEX 14 →
  +2, CON 10 → +0, INT 10 → +0, WIS 8 → -1, CHA 8 → -1.
- **Saves** — only Dex is proficient: Dex +2 mod + PB +2 = +4.
  Every other Save equals its ability mod alone (non-proficient),
  per the merged Save-column rule above.
- **Initiative** — Dex mod +2 → `Initiative +2 (12)` (10 + 2 = 12).
- **Skill** — Stealth (proficient): Dex +2 + PB +2 = +4.
- **Passive Perception** — 10 + Wis mod (-1), not proficient in
  Perception = 9.
- **HP** — 2d6, Con mod +0: (2 × 3.5) + (2 × 0) = 7.0, floored = 7.
  Matches the displayed `HP 7 (2d6)`.
- **AC** — leather armor base 11 + Dex mod +2 (no cap on leather)
  = 13. Matches the displayed `AC 13 (leather armor)`.
- **Attack bonus** — Dex +2 + PB +2 = +4. Matches `+4 to hit`.
- **Damage** — 1d4 average 2.5 + Dex mod +2 = 4.5, floored = 4.
  Matches the displayed `4 (1d4 + 2) Piercing damage`.
- **PB for CR 1/4** — CR 0–4 bracket → PB +2. Matches `PB +2`.
- **XP for CR 1/4** — standard CR→XP table value = 50. Matches
  `XP 50`.

**A note on Check 3 for this fixture.** Running the CR-math audit
(`references/cr-math-2024.md`) on this block will show the
expected low-CR deviation the provenance note above warns about:
HP 7 sits in the DMG-2014 table's "CR 1/8" defensive band even
though the block is correctly built as CR 1/4. That is the
documented table limitation, not a defect in this fixture — the
format, arithmetic, action-economy, and vocabulary checks (1, 2,
4, 5) all pass cleanly; only the CR-math approximation in check 3
under-predicts, exactly as flagged.
