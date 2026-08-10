# Feat Effect Library — Reusable Mechanical Bricks

Official 2024 feats are assembled from a small vocabulary of recurring
mechanical bricks. Build custom feats from these bricks: **2–3 bricks
maximum per feat, exactly one of them the signature**. A feat whose
every brick exists elsewhere is bland; a feat whose every brick is novel
is unreadable. One new thing, anchored by familiar ones.

> **Shared definitions** (conditions, damage types, recharge/rest
> semantics, the CR → XP → PB table, the MM 2024 stat block layout,
> and the 2024 deltas): see
> `../../../references/5e-2024-baseline.md` — do not redefine here.
> The resource-pattern table below names the feat-specific *usage
> vocabulary* built on top of the shared Long Rest / Short Rest /
> recharge semantics — it does not redefine what a rest is.

## Resource Patterns (the 2024 engines)

| Pattern | Expected usage | Official examples |
|---|---|---|
| **Once per turn** | Every round, self-limiting in nova turns | Savage Attacker, Great Weapon Master's rider |
| **Per Long Rest (1×)** | Once per adventuring day — story-beat sized | Magic Initiate's free cast |
| **Per Short or Long Rest** | 2–3× per day — encounter-sized | (common on class features; rare on feats — use sparingly) |
| **PB per Long Rest** | Scales 2 → 6 across the game — the 2024 default for countable resources | Lucky's Luck Points, Musician's Inspiration |
| **Recharge on Initiative** | Once per combat, flavor of readiness | Boon of Fate |
| **Consumable-gated** | Limited by an item's uses (Healer's Kit) or the target's own resources (Hit Point Dice) — self-balancing through cost | Healer's Battle Medic |

Pick the pattern by asking *how often should the table see this?* —
then never combine two resource patterns in one feat.

## Combat Bricks

**Attack riders** (resolve on hit, once per turn):
- Bonus damage: +PB damage on hit with [weapon class], once per turn
  (GWM pattern). Dice riders (+1d6) read as 2014 — prefer PB.
- Forced movement: push 10 ft / knock Prone on hit, often gated by a
  save or size (Crusher, Tavern Brawler patterns).
- Debuff riders: reduce Speed, no Reactions until next turn
  (Slasher, Sentinel patterns).

**Defensive bricks:**
- Reactions that protect: impose Disadvantage (Protection), halve or
  reduce damage (Interception), retaliate (Sentinel).
- Conditional resistance: against one damage type, in one stance —
  permanent broad resistance is Epic Boon territory (Energy Resistance).
- Temp HP pulses: gain PB temp HP when [condition] — fine on General,
  generous on Origin.
- Rerolls: reroll a failed save 1/Long Rest; reroll 1s on specific dice
  (Healer, Great Weapon Fighting patterns).

**Action economy bricks — DANGER ZONE.**
Action economy is the most explosive currency in 5e. Official feats
spend it only with triggers attached:
- Bonus Action attack **only after a crit or a kill** (GWM's Hew).
- Bonus Action utility (Disengage — Boon of Speed; Study — Keen Mind)
  is safe; Bonus Action *attacks* without a trigger are not.
- Extra Reactions, extra turns, free Actions: **never** below Epic
  Boon, and even there avoid loops (see balance-and-anti-patterns.md).

**Weapon Mastery interactions (new 2024 subsystem):**
- Weapon Mastery properties (Sap, Vex, Topple, Cleave, Graze, Nick,
  Push, Slow) are gated behind class features. A feat may *extend*
  mastery (use a second property, swap faster) but should not *grant*
  mastery wholesale to classes that lack it — that walks on the Fighter.
- The official lever: Martial Weapon Training grants proficiency, not
  mastery. Respect that line.

## Exploration Bricks

- **Movement:** +10 ft Speed (Speedy pattern — General-grade with ASI),
  Climb or Swim Speed equal to Speed, ignore Difficult Terrain when
  Dashing (Speedy), standing jump distance.
- **Senses:** Darkvision 60 ft or +60 ft extension, Blindsight 10 ft
  (Blind Fighting — note how short the range is). Truesight is
  exclusively Epic (Boon of Truesight).
- **Survival texture:** forage for PB creatures, never lost by
  nonmagical means, weather immunity — cheap bricks, good Origin
  material, fine as the *third* brick of a General feat.
- **Tools and crafting:** proficiency + crafting discounts/speed
  (Crafter pattern), portable workshop tricks.

## Social Bricks

- **Proficiency grants:** 1–3 skills/tools (Skilled = 3 is the budget
  ceiling). Expertise on a feat is rare officially (Skill Expert 2014;
  in 2024, Boon of Skill) — treat Expertise as 2 bricks.
- **Conditional Advantage:** on Influence checks against [a faction /
  creatures you share a language with / people you've dined with] —
  the condition is the balance lever.
- **Reading people:** learn one of a creature's Bonds/Flaws after 1
  minute of talk; Insight vs Deception riders.
- **Narrative contacts:** "you know someone in every port" — zero math,
  high table value, classic Origin material.
- **Heroic Inspiration engines:** grant it to allies after a rest
  (Musician), gain it when you roll a 1 (Human's racial trait — don't
  duplicate), gain it on a long social ritual.

## Magic Bricks

- **The Magic Initiate chassis:** 2 cantrips + 1 level-1 spell from one
  list, 1 free cast/Long Rest, re-castable with slots. Reskin by list,
  theme-restrict the choices ("only fire spells") for a tighter feat.
- **The touched chassis (Fey-Touched / Shadow-Touched):** +1 mental ASI
  + Misty Step-grade signature spell + 1 thematic level-1 spell, each
  free 1/Long Rest. The General-feat way to grant a level-2 spell.
- **Concentration support:** Advantage on Concentration saves (War
  Caster) — do not stack further Concentration protection on top.
- **Ritual access:** the Ritual Caster pattern — utility spellcasting
  with a time cost, almost free in balance terms.
- **Component waivers:** cast with hands full / observed casting
  appears mundane — texture bricks, cheap.

## Information Bricks

Information is the worst-calibrated benefit in homebrew because it does
not measure in DPR — it measures in **closed questions per rest** and in
investigation scenes saved. Working rate: 1 closed question per Long
Rest ≈ ½ feat.

| Brick | Mechanical template | Official benchmark | Indicative cost |
|---|---|---|---|
| **Closed oracle** | 1/Long Rest, 10 minutes of practice, question about an action within the hour → *weal / woe / ambiguous* | *Augury* (level 2, ritual) | ≈ ½ feat (Origin-grade if practice conditions are strong) |
| **Detection at range** | Perceive ONE named anomaly category in a fixed radius (30–60 ft), passive or action | *Detect Magic* ritual; Divine Sense | ⅓–½ feat depending on category rarity |
| **Intent reading** | After ≥ 1 minute of interaction, contested check → ONE fact defined in advance | Insight vs Deception; *Detect Thoughts* (surface) | ⅓ feat; ½ if the fact is strong |
| **Diagnostic** | 1 minute of examination → honest mechanical data (Hit Point Dice left, poisons/diseases, damage types < 24 h) | Medicine proficiency | ⅓ feat, excellent support brick |

- **Closed oracle.** Three balance levers, set together: (1) the
  **answer menu** — never free text; weal/woe is the standard, a fourth
  answer is a real buff; (2) the **practice conditions** — place
  (outdoors, altar, water), medium (birds, bones, smoke), time window
  (the action must occur within the hour): each condition removed is a
  power step; (3) the **ambiguous answer is mandatory** ("the omens
  scatter") — it is the GM's relief valve against investigation
  short-circuits, and it is non-negotiable. Trap: an oracle without a
  time window becomes a universal lie detector in interrogations.
- **Detection at range.** The category must be named and narrow
  (temporal anomalies, Undead, hidden passages — never "danger").
  Passive is legal only if the category shows up at most about once per
  typical session; otherwise require an action. Range: 30 ft Origin,
  60 ft General, line of sight at Epic.
- **Intent reading.** The fact learned is written **in the feat's
  text**, not chosen at use time ("whether it conceals its identity,"
  "the emotion it suppresses hardest," "its intent at the moment of a
  bargain"). Two facts = twice the price. Always a contested check —
  never a flat DC, never an automatic read below Epic (Truesight is the
  precedent for "always true").
- **Diagnostic.** Honest mechanical information (Hit Point Dice,
  conditions, observed resistances) is undervalued in homebrew: it is
  precious and steals no scene. Ceiling: it never reveals a statistic
  hidden by design (a boss phase, a surprise immunity) without GM
  assent.

**Family scaling:** Origin = 1 closed question/Long Rest under
conditions; General = ASI + a broader question OR lighter conditions;
Epic = the question becomes near-permanent (Truesight, Boon of Fate).

*Illustrations: see `examples/feat-creator-dons-zarathar.md` (Lecture
des vols, Sens des strates, Lire sous le masque, Sokoros's favor).*

## Bond & Companion Bricks

A feat companion is **a sensor and an angle, never an attacker** — a
second attacking body is a class feature (Beast Master). What this
family sells: eyes elsewhere, and the price that comes with them.

| Brick | Mechanical template | Official benchmark | Indicative cost |
|---|---|---|---|
| **Shared senses** | Action or Bonus Action: perceive through the companion; blind and deaf to your own body meanwhile | *Find Familiar* (action) | ½ feat at will; ⅓ if 1/rest |
| **Telepathic tether** | Link at range; impressions (Origin) vs sentences (General) | Familiar 100 ft; *Telepathic* feat (one-way) | ⅓ feat; content costs more than range |
| **Positional rider** | While the companion is within 5 ft of the target: ignore half cover and/or long-range Disadvantage | The "cover" half of *Sharpshooter*; anti-model: Pack Tactics | ½ feat — the companion exposes itself |
| **The bond's price** | Familiar-grade stats, no HP scaling; severing the bond has a written cost | Beast Master (the precedent for loss) | The defensive half of the budget — not optional |

- **Shared senses.** Three knobs: frequency (1/Long Rest → PB/Long
  Rest → at will), action required (action → Bonus Action), and
  self-blindness (the *Find Familiar* version leaves you blind and deaf
  to your own body — removing that is a notable buff). At will + Bonus
  Action is the General ceiling.
- **Telepathic tether.** Range scales in official steps: 100 ft
  (familiar) → 1 mile → further at high General. The real price tier is
  not distance but **content**: simple impressions (danger, direction,
  count) = Origin; full sentences = General; permanent sensory sharing
  = Epic. One-way vs two-way also counts (*Telepathic* is one-way — a
  design choice, not an oversight).
- **Positional rider.** The safe wording sells a **viewing angle**
  (ignore half cover, cancel long-range Disadvantage), never raw
  Advantage — Pack Tactics on a PC breaks the attack curve. The cost is
  built in: the brick is worth nothing unless the companion stands next
  to the enemy, i.e. in the kill zone. Never cancel that cost with
  another brick in the same feat (the unkillable companion is the
  anti-pattern).
- **The bond's price.** Write the clauses into the feat, do not leave
  them to the GM: what happens when the companion dies (Exhaustion
  levels, loss of benefits until a new ritual) AND what prolonged
  separation costs. A bond feat without a severance clause is
  incomplete — it is the defensive half of its budget.

**Family scaling:** Origin = shared senses 1/rest + impressions;
General = ASI + at-will senses + extended range + one positional rider;
Epic = permanent sensory fusion, and the bond survives death (which is
a problem).

*Illustrations: see `examples/feat-creator-dons-zarathar.md` (Ciel
partagé, Serres jumelles, and the Fauconnier's curse as an exemplary
severance clause).*

## Debt & Observance Bricks

These regulators **replace** the standard resource patterns (1/Long
Rest, PB/Long Rest) — they never stack with them. "1/Long Rest AND an
observance" is double taxation and makes the feat unplayable.

| Brick | Mechanical template | Official benchmark | Indicative cost |
|---|---|---|---|
| **Observance gate** | The resource does not recharge until an act is performed before the end of the next Long Rest | Equivalent to 1/Long Rest if the act fits an ordinary day | Neutral if playable; a disguised nerf if the act is rare |
| **Capped inventory** | Hold N narrative charges, N = Proficiency Bonus (or a flat cap if the feat must not grow) | Luck Points (PB/Long Rest) | The cap is the balance |
| **Non-gold currency** | The benefit trades outside gold (dreams, favors, secrets) | None — new territory | A value range in the Design Notes is mandatory |
| **Debt hook** | The feat is born indebted, via the narrative prerequisite | The warlock pact as fiction | Zero math; high hook value |

- **Observance gate.** Three writing requirements: (1) the act is
  **scenic** (face it, watch over a sleeper, give something back to the
  sea), not bookkeeping ("pray three times"); (2) it is **verifiable at
  the table** — the GM can say whether it happened; (3) the text states
  the failure case: the resource does not recharge, full stop — no
  stacked punishment. Calibration: if the observance routinely fails
  through campaign logistics (a sailor far from the sea), it is a
  disguised nerf — either own that friction or widen the act.
- **Capped inventory.** PB is the default cap; a flat cap (3) is fine
  for a feat that should not grow. The golden rule: **the inventory's
  contents have no mechanical value** (a held dream grants no bonus) —
  their value is market and story, otherwise the inventory becomes a
  bag of spell charges and changes family. If the inventory "leaks"
  (an item escapes), the retention check must scale with the stock,
  never a flat DC.
- **Non-gold currency.** The only brick with no official benchmark —
  hence the obligation: the feat's Design Notes set the market's order
  of magnitude ("a mundane dream: a few silver; a Councilor's
  nightmare: a full favor"), because an unpriced market makes the feat
  either free or broken. The GM remains the market, but the designer
  owes the GM the scale.
- **Debt hook.** The debt is a **bonded hook**: it belongs to the GM,
  calls at the worst moment, and never settles itself ("you still owe
  the price"). Zero math — never use it to justify a bigger benefit: a
  narrative debt does not buy mechanical power, it buys *presence* at
  the table.

**Family scaling:** these bricks scale by **gravity**, not power —
Origin: the observance is a personal rite; General: it binds third
parties; Epic: the creditor is an entity, and defaulting has mechanics.

*Illustrations: see `examples/feat-creator-dons-zarathar.md` (Voix de
l'Autel's six observances, the Voleur de Rêves' itching inventory, the
Pirates' debt).*

## Scaling Knobs — One Concept, Three Power Levels

To grow a brick from one category to the next, turn exactly one knob:
**add the ASI and remove a restriction** (Origin → General), or
**remove the resource limit / make it permanent** (General → Epic Boon).

| Concept | Origin version | General version | Epic Boon version |
|---|---|---|---|
| Shadow affinity | Advantage on Stealth in Dim Light, 1 free *Minor Illusion* | +1 Dex/Cha, cast *Invisibility* on self 1/Long Rest | Invisibility + resistance whenever in Dim Light or Darkness (= Boon of the Night Spirit) |
| Battle luck | Reroll one damage die per turn (= Savage Attacker) | +1 Str/Dex, turn one miss into a reroll PB/Long Rest | Once per turn, turn a miss into a hit (= Boon of Combat Prowess) |
| Skill mastery | 3 proficiencies (= Skilled) | +1 any, 1 proficiency + 1 Expertise (= Skill Expert chassis) | All skills + 1 Expertise (= Boon of Skill) |

If you cannot place your concept on this ladder, you do not yet know
what the feat's signature is — go back to concept before writing text.
