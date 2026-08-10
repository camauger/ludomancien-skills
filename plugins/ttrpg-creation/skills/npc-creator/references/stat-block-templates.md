# Stat Block Templates

D&D 5e stat block frameworks at different complexity levels. Choose tier based on NPC's importance and expected interaction type.

## Tier 1: Background NPC (No Combat Expected)

**Use for:** Shopkeepers, servants, random citizens, one-scene characters

**Include:**
- Name and creature type
- Brief ability scores (just modifiers, not full scores)
- 1-2 relevant skills
- Key trait or two
- No combat abilities needed

**Example:**

```
# Mira the Baker
*Medium Humanoid, Neutral Good*

**Skills** Insight +3, Persuasion +4 / **Languages** Common, Dwarvish

**Traits**
**Local Gossip.** Mira has advantage on Intelligence checks to recall 
information about local events and residents.

**Generous Spirit.** Mira tends to give regulars extra pastries and 
has developed loyal customer base.
```

---

## Tier 2: Significant NPC (Social Focus, Possible Combat)

**Use for:** Quest givers, allies, recurring characters, social encounters

**Include:**
- Full stat block header (AC, Initiative, HP, Speed)
- Ability table with Mod and Save columns integrated (no separate
  Saving Throws line)
- 2-3 traits that support their role
- 1-2 social abilities
- Basic combat actions if needed
- CR line with integrated proficiency bonus

**Example:**

```
# Magistrate Vorn
*Medium Humanoid, Lawful Neutral*

**AC** 12 (fine clothing)  **Initiative** +1 (11)
**HP** 27 (6d8)
**Speed** 30 ft.

| Ability | Score | Mod | Save |
|---|---|---|---|
| STR | 10 | +0 | +0 |
| DEX | 12 | +1 | +1 |
| CON | 10 | +0 | +0 |
| INT | 16 | +3 | +5 |
| WIS | 14 | +2 | +4 |
| CHA | 15 | +2 | +2 |

**Skills** Insight +6, Intimidation +4, Persuasion +6, History +5 /
**Senses** Passive Perception 12 / **Languages** Common, Elvish, Draconic /
**CR** 1 (XP 200; PB +2)

**Traits**
**Legal Authority.** Magistrate Vorn can issue arrest warrants and has 
advantage on Charisma checks when dealing with city officials.

**Burden of Guilt.** Vorn takes bribes but suffers for it. He has 
disadvantage on Wisdom saves against effects that exploit guilt or shame.

**Actions**
**Rapier.** *Melee Attack Roll:* +3, reach 5 ft. *Hit:* 5 (1d8 + 1)
piercing damage.

**Call for Guards.** Vorn summons 1d4 guards who arrive in 1d4 rounds.
```

---

## Tier 3: Major NPC (Full Combat Capable)

**Use for:** Bosses, major allies/enemies, complex recurring characters

**Include:**
- Complete stat block with all defenses
- Full ability table with Mod and Save columns integrated (no separate
  Saving Throws line)
- Resistances and a single merged Immunities line (damage types, then
  conditions) where appropriate
- 3-5 traits that define their capabilities
- Multiple action options
- Bonus actions
- Reactions
- Legendary actions only if the NPC is built as a solo boss fight —
  this is a narrative-role call, not a CR 5+ threshold
- Gear line (merged into the stat block header) for notable equipment

**Example Structure:**

```
# [Name]
*[Size] [Type] ([tags]), [Alignment]*

**AC** [number] ([armor type/explanation])  **Initiative** +[X] ([10+X])
**HP** [number] ([hit dice calculation])
**Speed** [speed]

| Ability | Score | Mod | Save |
|---|---|---|---|
| STR | XX | +X | +X |
| DEX | XX | +X | +X |
| CON | XX | +X | +X |
| INT | XX | +X | +X |
| WIS | XX | +X | +X |
| CHA | XX | +X | +X |

**Skills** [list with bonuses] / **Resistances** [damage types, if any] /
**Immunities** [damage types, then conditions — one merged line, if any] /
**Gear** [equipment carried, if any] / **Senses** [vision types],
Passive Perception [number] / **Languages** [list] /
**CR** [value] (XP [value]; PB +[value])

**Traits**
[3-5 defining mechanical traits]

**Actions**
**Multiattack.** [if appropriate]
[2-4 combat actions, using *Melee/Ranged Attack Roll:* or a saving
throw block — see monster-creator's Stat block layout section]

**Bonus Actions** (if any)
[1-2 bonus actions if appropriate]

**Reactions** (if any)
[1-2 reactions if appropriate]

**Legendary Actions** (only for NPCs built as solo boss fights)
[Name] can take 3 legendary actions, choosing from below...
[2-3 legendary action options]
```

Only include a field line (**Skills**, **Resistances**, **Immunities**,
**Gear**) when the NPC actually has something for it — never emit an
empty field line. Never use 2014-style attack-roll phrasing, a
standalone Saving Throws line, or separate damage/condition immunity
lines — see monster-creator's SKILL.md ("Stat block layout" section,
"Forbidden 2014 syntax") for the full list.

---

## Spellcasting NPCs

### Divine Casters (Clerics, Paladins)

**Spellcasting Trait Format:**

```
**Spellcasting.** [Name] is a [level]th-level cleric. Their spellcasting 
ability is Wisdom (spell save DC [number]). 
They have the following cleric spells prepared:

- Cantrips (at will): [list]
- 1st level ([slots] slots): [list]
- 2nd level ([slots] slots): [list]
[etc.]
```

2024 syntax: the trait states only the save DC, no "+[number] to hit
with spell attacks" suffix (that's the 2014 form). A prepared spell
that makes an attack roll (e.g. Sacred Flame is save-based, but
Guiding Bolt or a cantrip attack spell is not) gets its own action
entry with `Melee Attack Roll:` / `Ranged Attack Roll:` and its own
`+[number]`, same as monster-creator's convention.

**Choosing Spells:**
- Match spells to character concept and role
- Include utility spells for non-combat scenes
- Healing for support NPCs
- Offensive spells for combat threats
- Thematic spells (death domain for necromancer, trickery for spy)

### Arcane Casters (Wizards, Sorcerers, Warlocks)

Same format but note:
- Wizards use Intelligence
- Sorcerers/Warlocks use Charisma
- Warlocks have limited spell slots but regain on short rest
- Consider including signature spells that define the character

---

## Challenge Rating Guidelines

**CR 0-1/4:** Commoners, basic guards, servants
- HP: 1-10
- Attack bonus: +2 to +4
- Damage: 1d6+modifier
- AC: 10-13

**CR 1/2-2:** Skilled professionals, minor threats
- HP: 11-50
- Attack bonus: +3 to +5
- Damage: 1d8-2d6+modifier
- AC: 12-15
- 1-2 special abilities

**CR 3-5:** Veteran warriors, mid-level casters, significant threats
- HP: 51-100
- Attack bonus: +4 to +7
- Damage: 2d8-3d8+modifier
- AC: 13-17
- 2-3 special abilities
- Possibly multiattack

**CR 6-10:** Elite warriors, high-level casters, boss-tier enemies
- HP: 100-200
- Attack bonus: +6 to +9
- Damage: 3d8-4d10+modifier
- AC: 15-19
- 3-5 special abilities
- Multiattack likely
- Legendary actions if built as a solo boss fight (not a default at
  this CR)

**CR 11+:** Epic threats, major campaign villains
- HP: 200+
- Attack bonus: +8 to +13
- Damage: 4d10+modifier or higher
- AC: 17-22
- 4-6 special abilities
- Multiattack standard
- Legendary actions recommended when the NPC is a solo boss fight
- Lair actions if appropriate

---

## Special Ability Design

### Combat Abilities

**Offensive:**
- Extra damage on specific conditions
- Area effects
- Debuffs/conditions
- Multi-target abilities

**Defensive:**
- Damage resistance/immunity
- Regeneration
- Counter-attacks
- Escape mechanisms

**Utility:**
- Mobility enhancements
- Battlefield control
- Support for allies
- Information gathering

### Social Abilities

**Insight-Based:**
```
**Read Intentions.** [Name] has advantage on Wisdom (Insight) checks 
to determine if someone is lying or hiding something.
```

**Persuasion-Based:**
```
**Silver Tongue.** Once per day, [Name] can automatically succeed on 
a Charisma (Persuasion) check of DC 20 or lower.
```

**Intimidation-Based:**
```
**Terrifying Presence.** Creatures within 30 feet that can see [Name] 
must succeed on DC X Wisdom save or be frightened for 1 minute.
```

### Thematic Abilities

Match abilities to character concept:

**Courtesan Example:**
```
**Alluring Presence.** Creatures of [Name]'s choice within 10 feet have 
disadvantage on Wisdom (Perception) checks to notice anything other than 
[Name].
```

**Corrupt Official Example:**
```
**Web of Influence.** [Name] can make a DC 15 Charisma check to call 
in a favor from a city official, gaining information or minor assistance.
```

**Veteran Soldier Example:**
```
**Battle Commands.** As bonus action, [Name] can grant an ally within 
60 feet advantage on their next attack roll.
```

---

## Balancing Guidelines

Don't reverse-engineer CR from an ad hoc formula — for CR math, follow
`monster-creator`'s cr-design-protocol; validate any table-facing stat
block with `stat-block-validator`.

Qualitative adjustments still apply on top of that benchmark-driven
process:

Adjust up for:
- Multiple powerful abilities
- Legendary actions
- Regeneration
- Crowd control

Adjust down for:
- Glass cannon (high damage, low HP)
- Limited uses per day
- Requires setup rounds

---

## Quick Reference: NPC Tier Selection

**Just name-dropped once?** → Tier 1 (or just description)
**Appears 2-3 times, social role?** → Tier 2
**Central to quest/arc, combat likely?** → Tier 3
**Campaign-level importance, built as a solo boss fight?** → Tier 3 +
Legendary Actions

**Time-saving tip:** Start with Tier 2 for most NPCs. Add Tier 3 details only when combat becomes likely. You can always upgrade an NPC between sessions.
