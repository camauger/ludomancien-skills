# XP Budget and Difficulty — D&D 5e 2024

The numerical anchors for calibrating combat encounter difficulty in
D&D 5e 2024.

**Honest note on sources:** the 2024 Dungeon Master's Guide revised
the encounter-building chapter, simplifying the 2014 "Easy / Medium /
Hard / Deadly" tiers into "Low / Moderate / High" and replacing the
2014 group multiplier with a purely additive budget (sum monster XP
directly, no group-size multiplier — see Section 3). The benchmarks
below are the 2024 table, not a 2014 holdover. Use as **design
targets** — verify against the 2024 DMG before publishing commercial
content.

---

## 1. The Three Difficulty Tiers (DMG 2024)

| Tier | What it means | Resource consumption | Risk of PC death |
|---|---|---|---|
| Low | Easy encounter; obstacle, not crisis | ~25% of daily resources | Negligible |
| Moderate | Standard encounter | ~50% of daily resources | Low but real |
| High | Hard encounter; party tested | ~75% of daily resources | Significant; PCs may go down |

The 2024 "High" subsumes the 2014 "Hard" and the lower band of
"Deadly." For genuinely punishing encounters that risk TPK, push
above the High threshold by 25–50% with explicit GM warning.

### "Deadly" doesn't disappear

The 2024 system removed "Deadly" as a separate tier but acknowledges
that High encounters can be designed to be deadlier by:

- Hitting the upper end of the High XP budget
- Adding terrain hazards
- Stacking environmental pressure (time, witnesses, escape blocked)
- Selecting monsters whose abilities counter the party (anti-caster
  for caster-heavy parties, ranged for melee parties)

---

## 2. XP Budget per Character per Level

This table gives the XP budget *per PC* at each level for each
difficulty tier. Multiply by party size for the total budget.

| Level | Low (per PC) | Moderate (per PC) | High (per PC) |
|---|---|---|---|
| 1 | 50 | 75 | 100 |
| 2 | 100 | 150 | 200 |
| 3 | 150 | 225 | 400 |
| 4 | 250 | 375 | 500 |
| 5 | 500 | 750 | 1,100 |
| 6 | 600 | 1,000 | 1,400 |
| 7 | 750 | 1,300 | 1,700 |
| 8 | 1,000 | 1,700 | 2,100 |
| 9 | 1,300 | 2,000 | 2,400 |
| 10 | 1,600 | 2,300 | 2,800 |
| 11 | 1,900 | 2,900 | 3,600 |
| 12 | 2,200 | 3,700 | 4,500 |
| 13 | 2,600 | 4,200 | 5,100 |
| 14 | 2,900 | 4,900 | 5,700 |
| 15 | 3,300 | 5,400 | 6,400 |
| 16 | 3,800 | 6,100 | 7,200 |
| 17 | 4,500 | 7,200 | 8,800 |
| 18 | 4,900 | 7,500 | 9,500 |
| 19 | 5,700 | 8,500 | 10,900 |
| 20 | 6,400 | 9,500 | 12,700 |

### Reading the table

A party of 4 PCs at level 5:

- **Low encounter:** 4 × 500 = 2,000 XP total
- **Moderate encounter:** 4 × 750 = 3,000 XP total
- **High encounter:** 4 × 1,100 = 4,400 XP total

The XP budget is the *sum of monster XP values* you can spend on
the encounter.

### Cross-checking against monster XP

Monster XP by Challenge Rating (from `cr-design-protocol-2024.md`
in the `monster-creator` skill):

| CR | XP |
|---|---|
| 0 | 0 or 10 |
| 1/8 | 25 |
| 1/4 | 50 |
| 1/2 | 100 |
| 1 | 200 |
| 2 | 450 |
| 3 | 700 |
| 4 | 1,100 |
| 5 | 1,800 |
| 6 | 2,300 |
| 7 | 2,900 |
| 8 | 3,900 |
| 9 | 5,000 |
| 10 | 5,900 |
| 11 | 7,200 |
| 12 | 8,400 |
| 13 | 10,000 |
| 14 | 11,500 |
| 15 | 13,000 |
| 16 | 15,000 |
| 17 | 18,000 |
| 18 | 20,000 |
| 19 | 22,000 |
| 20 | 25,000 |

For the 4 PCs at level 5 with a 3,000 XP Moderate budget:
- 1 monster at CR 5 (1,800 XP) + 2 CR 1 (400 XP) = 2,200 → underbudget
- 1 monster at CR 6 (2,300 XP) + 2 CR 1/2 (200 XP) = 2,500 → slight under
- 1 monster at CR 7 (2,900 XP) → at budget, single-monster fight
- 4 monsters at CR 2 (1,800 XP) → underbudget against the 3,000 XP
  target; add another monster or two to reach budget. No multiplier
  applies — the 2024 budget is additive, so this total is simply
  short (see Section 3)

---

## 3. Multi-Monster Adjustment (2024 Approach)

The 2014 DMG used an explicit multiplier table to account for the
action economy advantage of multiple monsters against a single
party. **The 2024 DMG drops that multiplier entirely.** Encounter
budgets are purely additive: sum each monster's XP directly and
compare that sum to the party's budget. Do not scale the total up by
any group-size factor — doing so double-counts the action-economy
cost the 2024 designers already priced into the budget bands
themselves, and under-fills every multi-monster encounter by roughly
one difficulty band.

A swarm of 4 CR 2 monsters is 1,800 raw XP, full stop — that is what
you compare against the 3,000 XP Moderate budget for 4 level-5 PCs
(underbudget; see Section 2).

**Qualitative note instead of a multiplier:** 8+ creatures: action
economy alone raises real difficulty — prefer fewer, stronger
monsters or add terrain (chokepoints, hazards) to keep an
8+-monster encounter from overwhelming the party through sheer
turn count rather than XP.

### Why this matters

The single-monster vs multi-monster distinction is the most
important balance variable. A solo monster, even at high CR, can
be focused down by a coordinated party. Multi-monster encounters
force the party to spread attention and consume more spell slots
per round — but that pressure is already reflected in the additive
XP total, not an extra multiplier on top of it.

---

## 4. Party Composition Adjustments

The default XP budget assumes a "typical" party: 2 martial + 1
caster + 1 hybrid, or similar balanced mix. Adjust for outliers:

### All-Martial Parties (4 PCs, all fighters/barbarians/paladins)

- **Strong against**: solo high-HP bosses (focused fire)
- **Weak against**: ranged-heavy enemies, save-or-suck spells from
  enemies, environments where movement matters
- **Adjustment**: encounters with strong AoE or save-based threats
  hit harder; bump High threshold by 10%

### All-Caster Parties (4 PCs, all wizards/sorcerers/druids)

- **Strong against**: groups of low-HP monsters (AoE), monsters
  with low save bonuses
- **Weak against**: solo high-HP bosses, anti-magic creatures,
  long combats (slot depletion)
- **Adjustment**: solo boss fights hit harder; reduce High threshold
  by 10% for solo bosses

### Mixed but Specialized (4 PCs, all rogues / all clerics)

- Adjust based on the specialization's strengths and weaknesses
- Generally, mono-class parties have a tighter "win window" — they
  excel at one thing and struggle with the inverse

### Party Size Adjustments

| Party size | Budget adjustment |
|---|---|
| 1 PC | XP per character × 1.5 (solo play; per-PC harder) |
| 2 PCs | XP per character × 1.25 |
| 3 PCs | XP per character × 1.1 |
| 4 PCs | Standard (×1.0) |
| 5 PCs | XP per character × 0.9 |
| 6 PCs | XP per character × 0.8 |
| 7+ PCs | XP per character × 0.7; consider splitting encounters |

Smaller parties benefit per-PC; larger parties spread the load.

### Magic Item Adjustment (DMG 2024 Guidance)

A party carrying strong magic items — multiple Rare+ items, or
Uncommon items across most of the party — plays roughly **one level
higher** than its character levels suggest. Budget accordingly: treat
a level 8 party with strong magic items as a level 9 party for
difficulty-tier purposes, and note the adjustment explicitly in the
calibration section so the gap isn't mistaken for a math error.

---

## 5. Adventuring Day Pacing (House Guidance)

**2024 dropped the daily XP budget.** The 2014 DMG's "Adventuring
Day XP" table — a per-character daily total meant to signal how many
encounters fit between long rests — does not appear in the 2024 DMG.
There is no official 2024 numeric daily budget to cross-check
against; treat any table claiming to be one as a 2014 holdover.

**House rule of thumb (not derived from an official table):** at
most tiers, budget **at most 2 Moderate + 1 High encounter** between
long rests, then adjust based on the attrition you actually observe
at the table — a party that's still at 80% resources after that mix
can absorb more; a party that's gutted after less should get fewer.
This is pacing guidance, not a budget to hit exactly.

### Pacing implication

For a single-encounter brief, daily pacing is just context — note
where in the day the encounter falls (Resource-depletion lever,
Section 6) and move on. For a chain of encounters (use
`scenario-writer`), use the 2 Moderate + 1 High rule of thumb as a
starting shape for the day, then tune it against observed attrition
rather than a fixed XP ceiling.

---

## 6. Adjustment Levers Within the XP Budget

Two encounters with the same XP can feel very different. Use these
levers to shape *feel* without changing *difficulty*:

### Action economy lever

- **Solo monster** = boss fight feel, focused attention
- **2–3 monsters** = mid-CR ensemble, role variety
- **4+ monsters** = horde feel, spread attention, AoE-favoring

Same XP, different texture. Match the lever to the narrative beat.

### Surprise lever (ambush design, 2024 rule)

There is no surprise round in 2024. A surprised creature instead
rolls **Initiative at Disadvantage** — it still acts on its own
initiative count, just with a worse chance of acting early. Design
ambushes around that mechanic, not around a phantom "free round" for
the ambushers:

- **Ambush the party:** the monsters get a normal turn; the surprised
  PCs individually roll Initiative at Disadvantage, so some PCs may
  still act before any monster does. Don't script "the monsters get
  a free round" — resolve it through Initiative as normal.
- **Party ambushes the enemy:** same mechanic in reverse — surprised
  monsters roll Initiative at Disadvantage, which usually (not
  always) drops them below the party in turn order.
- Same XP budget, sharper texture: surprise doesn't add XP, it shifts
  who probably acts first — model it in the pre-calculated initiative
  order on the GM cheat sheet, don't hand-wave it.

### Power-level lever

- **One high-CR monster** = threat through a single dominant
  presence
- **Many low-CR monsters** = threat through quantity and chaos
- **Mixed CR (one high + several low)** = threat with hierarchy; the
  leader and the lieutenants

### Environment lever

Same monsters in different environments feel different:

- Open plains: full mobility, ranged advantage, no cover
- Dense forest: cover plentiful, melee favored
- Underground caves: tight spaces, terrain matters, no flight
- Urban alleyways: cover, witnesses, collateral
- Magical zones: terrain effects, save-based attrition

### Time pressure lever

- **No time pressure:** standard combat, full resource use possible
- **Soft time pressure:** the bell will ring in N rounds, alerting
  more enemies
- **Hard time pressure:** if you don't reach the goal in X rounds,
  the captured ally dies

Time pressure pushes the party to take risks they wouldn't otherwise
take — feels harder without changing XP.

### Resource-depletion lever

Where in the adventuring day does this encounter fall?

- **First encounter of the day:** party has full resources; high
  budget needed for High feel
- **Mid-day:** party is at 60% resources; standard budget
- **Late day, no long rest:** party is at 30% resources; reduce
  effective budget by ~25%

---

## 7. Calibration Worksheet

When designing an encounter, walk through:

1. **Party data**
   - Size: ___ PCs
   - Level: ___
   - Composition: ___

2. **Target difficulty**
   - Tier: ☐ Low ☐ Moderate ☐ High ☐ Above-High (warned)

3. **Budget calculation**
   - XP per PC at target tier: ___
   - Party size: ___
   - Composition adjustment: ___ (×__)
   - Resource-depletion adjustment: ___ (×__)
   - **Total budget: ___ XP**

4. **Monster selection**
   - Pick the action-economy lever (solo / ensemble / horde)
   - Choose monsters whose summed XP totals the target budget — no
     group-size multiplier; the sum is the final number
   - If the count reaches 8+ creatures, note the qualitative action-
     economy warning (Section 3) rather than inflating the XP total
   - Validate role distribution (don't put all Brutes)

5. **Environment overlay**
   - Terrain features (cover, elevation, hazards)
   - Time pressure (none, soft, hard)
   - Witnesses / collateral

6. **Sanity check**
   - Does this match the narrative beat?
   - Does this serve the campaign's pacing?
   - Is there an alternative win path beyond TPK?

---

## 8. Common Calibration Errors

### "Too many monsters at low CR"

Building a "horde" encounter for level 1 PCs with 8 CR 1/2 monsters
(total 800 XP) sounds reasonable against an XP budget of 800.
But the action economy (8 vs 4 actions per round) makes this
deadly — and the low save DCs from CR 1/2 monsters mean PCs save
out of conditions easily, making the fight long and grindy.

**Better:** 4 CR 1/2 + 1 CR 2 for ~1,000 XP. The mid-CR monster is
the threat anchor; the low-CR monsters are the bodyguards.

### "Solo high-CR boss"

A CR 11 monster alone against 4 level 7 PCs has 7,200 XP — well
beyond High threshold (6,800). It looks deadly.

But: the action economy is 4-to-1. The party will focus fire.
Without legendary actions or escape mechanics, the boss dies in
round 2 of round 3.

**Better:** add legendary actions (already factored in for some
CR 11 monsters), add 2–3 CR 1 minions to absorb concentration-
breaking attacks, OR escalate to a CR 13 boss with legendary
actions and lair effects.

### "Wrong CR for the threat type"

A "Hard" encounter for level 5 PCs (1,100 XP per PC, 4,400 total)
populated by a CR 7 monster (2,900 XP) is technically under-budget
but the *single CR 7* threat in a single fight has the right feel.

A "Hard" 4,400 budget filled with 8 CR 1 monsters is only 1,600 XP
(8 × 200) — well under-budget by the raw additive total, yet the
action economy (8 monster turns vs 4 PC turns) already feels
overwhelming for level 5 PCs without strong AoE. This is exactly the
8+-creature case from Section 3: don't chase the shortfall by
inflating the XP total with a multiplier — either add more bodies
until the sum actually reaches 4,400, or abandon the horde shape and
use fewer, stronger monsters instead.

**Better:** match the CR scale to the encounter intent (boss vs
horde) and let XP fall where it falls within the tier band.

### "Forgetting party composition"

The encounter passes all numerical checks but the party has 4
melee characters and the monster is a flying caster who breaks
line of sight. The fight is a frustrating chase.

**Better:** account for composition either by changing monsters
(grounded melee for melee parties) or by adding environment
features that mitigate the disadvantage (low ceilings, choke
points).

---

## 9. Two-Phase Calibration Check

After the initial design, validate:

### Phase 1: Math check

- [ ] Total monster XP (summed, no group-size multiplier) within
      ±10% of target budget
- [ ] 8+-creature encounters flagged with the qualitative action-
      economy note (Section 3), not an XP multiplier
- [ ] Composition adjustment applied
- [ ] Resource-depletion adjustment applied

### Phase 2: Texture check

- [ ] Action economy is reasonable (4 monsters vs 4 PCs, or 1 boss
      + 2 minions vs 4 PCs, etc.)
- [ ] Role distribution mixes Brutes / Soldiers / Artillery / etc.
- [ ] Environment supports rather than blocks party tactics
- [ ] Time pressure is intentional, not accidental
- [ ] An alternative win path exists beyond TPK
- [ ] The encounter serves the narrative beat (boss = identity-defining;
      ambush = surprise; defense = stakes)
