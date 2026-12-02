---
name: scenario-writer
description: Create complete, publication-ready TTRPG scenarios for D&D 5e (2024 rules) following professional magazine standards (Casus Belli style). Generates structured adventures with dynamic timelines, three-clue redundancy, standardized scene formatting, read-aloud text, flash-method NPCs, maps with numbered legends, handouts, and GM guidance boxes. Supports three structural templates — node-based exploration, Heist (Casing/Plan/Execution/Escape), and Time-pressure (visible clocks, scene time costs). Directly consumes a Scenario Design Brief from the `scenario-architect` agent (see "Consuming a Scenario Design Brief"), or a concept pitch, bullet points, or detailed outline. Produces 4-6 hour sessions with clear victory/failure conditions and sequel hooks. Use when creating one-shots, adventure modules, or scenario outlines for campaigns. Integrates with npc-creator, faction-creator, and settlement-toolkit-creator skills.
---

# Scenario Writer

Create professional, publication-ready TTRPG scenarios following magazine standards. Output is structured Markdown optimized for D&D 5e (2024 rules).

## Scenario Architecture Overview

A complete scenario contains:

```
# Title
*Evocative subtitle*

## Adventure Card (technical specs)
## En Bref (GM-only 10-line summary)
## Synopsis (atmospheric overview)
## Dynamic Timeline (J-3 to J+3)
## Structure (phase names depend on the chosen pattern — see below)
   ### Node-based: Act 1 Setup (~25%) / Act 2 Confrontation (~50%) / Act 3 Resolution (~25%)
   ### Heist: Casing / Plan / Execution (mandatory complication) / Escape
   ### Time-pressure: global clock + three visible sub-clocks, scenes as a costed menu
## Key NPCs (flash profiles)
## Key Locations (reference table)
## Major Encounters (encounter table)
## GM Quick Reference (one page: clocks, who is where when, key numbers)
## Flowchart (optional: Mermaid for screen, scene list for print)
## GM Prep Checklist
## Running Notes (atmosphere, themes, pacing)
## Handouts (player-facing documents)
## Technical Appendix (stats, treasure, XP, consequences)
```

## Core Design Principles

### The Three-Clue Rule

For every crucial piece of information needed to advance the plot, provide **three different ways** to obtain it:
- A witness or NPC who knows
- A physical clue (document, object, trace)
- An alternative method (divination, research, bribery)

This prevents game-blocking failed rolls.

When a scene's read-aloud is drafted or polished with `read-aloud-crafter`, hand along each clue as a load-bearing element (see that skill's Workflow Step 2 and its clue-preservation check, Workflow Step 5). The three-clue rule guarantees three independent paths to the information; the clue-preservation check guards the one path that runs through prose, so tone doesn't quietly narrate a clue into invisibility after this skill already guaranteed it a way through.

### Node Structure (Not Railroad)

The default structure pattern. Avoid linear scene progression (A → B →
C). Instead:
- Starting situation + 3 possible leads/locations
- All paths eventually converge on the finale
- Player choice determines order, not outcome

Two non-nodal alternatives — **Heist** and **Time-pressure** — are
available for scenarios that call for them; see "Choose the Structure
Pattern" under Workflow Step 2.

### Dynamic Timeline

Define what happens **if the PCs don't intervene**:

```markdown
## Dynamic Timeline

**J-3 (Three nights ago)**: Bishop Morvaine visits the House of Red Vows, 
confesses to making a deal with the entity. Cirelle hears the confession, 
realizes its implications, flees in terror.

**J-2**: Cirelle reaches Echo's apartment, shares what she heard. Echo helps 
her hide but doesn't know where she goes next. Bishop Morvaine realizes 
Cirelle heard too much, begins searching for her.

**J-1**: Rumors spread through the Quarter about a "whispered confession." 
Multiple factions become aware that Cirelle knows something dangerous. 
The Shadow (entity-touched assassin) is dispatched to silence her.

**J+0 (Adventure starts)**: PCs arrive in the Pleasure Quarter. Madame 
Lirael approaches them, seeking help to find Cirelle before it's too late.

**J+1 (If PCs don't intervene)**: The Shadow locates Cirelle. She's 
silenced permanently. The secret remains hidden.

**J+2 (If PCs don't intervene)**: The entity's awakening accelerates. 
Church power structure begins to shift.

**J+3 (If PCs don't intervene)**: The truth is lost forever. The 
conspiracy deepens. Velnaris's balance shifts toward chaos.
```

This creates urgency and allows consequences for inaction.

## Consuming a Scenario Design Brief

If the input is a **Scenario Design Brief** produced by the
`scenario-architect` agent — Markdown with `## Technical Card`, `##
Content Boundaries`, `## Premise`, `## Antagonist & Faction Pressure`,
`## Stakes & Clock`, `## Structure Pattern`, `## Key NPCs`, `## Key
Locations`, `## Encounter Shortlist`, `## Design Tradeoffs Locked In`,
`## Open Questions for scenario-writer` — every section of that brief
has a named landing spot in this workflow. Do not re-derive decisions
the brief already made; consume them.

| Brief section | Lands in |
|---|---|
| **Technical Card** | Step 1 parameters (system, level, duration, tone) → Adventure Card header |
| **Content Boundaries** (lines/veils, mature content, safety tools) | Step 1's content-boundaries clarification and the GM Prep Checklist's safety-tools line; calibrates read-aloud intensity everywhere |
| **Premise** | Opening beat of the Dynamic Timeline (J+0) and the En Bref's first paragraph |
| **Antagonist & Faction Pressure** | Antagonist's flash profile plus the actors driving Dynamic Timeline entries J-3…J+3 |
| **Stakes & Clock** | Dynamic Timeline's "if PCs don't intervene" beats (J+1…J+3); the tick rate sets the timeline's granularity (hours vs. days vs. scene-beats) |
| **Structure Pattern** | Step 2 template choice — Node-based, Heist, or Time-pressure (below). If the brief names a pattern this skill has no template for (siege, chase, hybrid), adapt the closest template and flag the gap to the user rather than silently forcing node-based structure |
| **Key NPCs** | Flash-method profiles (Step 6) — reuse the given name/role/motive/stat-note as-is; only add the missing Appearance/Manner line, don't re-invent motive or role |
| **Key Locations** | Key Location Table (Step 10) |
| **Encounter Shortlist** | Major Encounters table (Step 10) plus the load-bearing scenes themselves (Step 5) — each shortlisted encounter becomes one full scene, keeping the brief's difficulty target and alternative-resolution path |
| **Design Tradeoffs Locked In** | Treated as closed decisions, not defaults — see the hard rule below |
| **Open Questions for scenario-writer** | Exactly what this skill resolves during prose: exact read-aloud wording, specific DCs, handout text |

**Hard rule: never silently re-decide a locked tradeoff.** If a scene
you're drafting seems to call for something the brief already closed
off — a different antagonist motive, a pillar-mix shift, a structure
pattern swap — do not quietly override it. Surface the conflict back
to the user in one sentence and let them decide. The brief represents
choices already made in dialogue with `scenario-architect`; overriding
them without asking breaks the handoff.

If the input is **not** a Scenario Design Brief — a concept pitch,
bullet points, or a detailed outline — proceed with Step 1 below.

## Workflow

### 1. Receive Scenario Brief

Accept input in any format:
- **Scenario Design Brief**: from `scenario-architect` — see "Consuming a Scenario Design Brief" above; every field maps to a step in this workflow
- **Concept pitch**: "Investigation into disappearing children in a mining town"
- **Bullet points**: "Underwater temple / Sahuagin cult / Stolen artifact / Ticking clock"
- **Detailed outline**: Full plot with specific requirements
- **Setting context**: Velnaris, Zarathar, Forgotten Realms, homebrew, etc.

Clarify if not specified:
- Target party level
- Expected duration (default: 4-6 hours / one session)
- Tone (heroic, noir, horror, comedic)
- Any content boundaries

### 2. Build Scenario Architecture

#### Create the "En Bref" Summary

Write a 10-line GM-only summary covering:
- Who is doing what, and why
- Where the action takes place
- Who/what is the antagonist
- What's the twist or complication
- What happens if PCs succeed/fail

#### Establish the Dynamic Timeline

Map events from backstory through potential futures:
- What already happened (setup)
- What's happening now (inciting incident)
- What will happen without intervention (stakes)

#### Choose the Structure Pattern

Default to node-based structure (below) unless the brief's **Structure
Pattern** field — or the user's request — names Heist or Time-pressure.
Each pattern below is a complete alternative to the node map, not a
variant of it: pick one.

#### Design the Node Map (default: node-based structure)

Create 3-5 major nodes (locations/scenes) with:
- Multiple entry points
- Internal objectives
- Connections to other nodes
- Information available at each

#### Heist Structure

Four phases, in order: **Casing → Plan → Execution (mandatory
complication) → Escape.** The core discipline: **players plan, the GM
does not.** Pre-write the target's obstacles (guards, locks, wards,
schedules) and the mandatory complication — never a scripted "correct"
plan. Whatever the players devise, run it against the obstacles you
prepared.

**Scene skeleton:**
- **Casing** (1-2 scenes) — PCs gather intel on the target: layout,
  guard schedule, security measures, who else wants in. This is where
  the three-clue rule lives for heists (below). Ends when the PCs feel
  ready to plan, or run out of casing time on the clock.
- **Plan** — no GM-authored scene. This is table time, not prep time:
  the players describe their approach aloud. Take notes; don't script
  outcomes for it.
- **Execution** (2-4 scenes) — the plan runs against the prepared
  obstacles. Partway through, trigger the **mandatory complication** —
  something goes wrong regardless of planning quality (a shift change
  moves early, a guard recognizes someone, a rival crew is already
  inside). This is not a punishment for a bad plan; it's the heist
  genre's contract with the table.
- **Escape** (1 scene) — getting out with (or without) the target.
  Consider a pursuit or a closing window (gates locking, guards
  converging).

**Where the three clues live:** the crucial information is the
target's security profile. Provide three independent ways to learn it
— an inside contact or fence who knows the layout, a physical clue
(blueprints, a schedule obtained by theft or bribery), and an
alternative method (scrying, disguise-and-recon, a favor traded with a
rival crew).

**End conditions:**
- **Full success** — target obtained, clean escape.
- **Partial success** — target obtained, escape compromised (chase,
  PCs marked, a contact burned).
- **Failure** — caught during Execution or Escape; target lost, and
  the complication's consequence sticks.

#### Time-pressure Structure

A tight global timeline with **three visible clocks**, and every scene
costs displayed time. Players choose scenes knowing exactly what each
one costs — tension comes from spending a scarce, ticking resource,
not from hidden pacing.

**Scene skeleton:**
- Establish one global countdown (e.g. "6 hours until the ritual") and
  post it to the players.
- Track **three sub-clocks** in parallel — typically the antagonist's
  progress, a rival faction's own approach, and a PC-facing resource or
  reputation clock. All three are visible to the players, not
  GM-secret.
- Offer each available scene with a stated time cost ("The morgue: 1
  hour. The archive: 3 hours, but thorough."). Picking a scene always
  means advancing the clocks by that cost, plus whatever a complication
  adds.
- There is no fixed act structure — scenes are a menu, not a sequence.
  The menu shrinks as options are used or expire.

**Where the three clues live:** because time is the scarce resource,
offer each crucial clue via a **fast** method (low time cost, less
complete), a **thorough** method (higher time cost, best information),
and a **wildcard** (bypasses time cost entirely at a resource or risk
cost — a favor spent, a magic item charge, a relationship burned). PCs
are never blocked; they trade time or risk for certainty.

**End conditions:**
- **Full success** — objective completed with clock time to spare.
- **Partial success** — objective completed but one or more sub-clocks
  filled, triggering that clock's complication.
- **Failure** — the global clock (or a critical sub-clock) fills first;
  resolve using the brief's Stakes & Clock "if PCs don't intervene"
  consequence.

### 3. Write the Technical Header

```markdown
# [SCENARIO TITLE]
*[Evocative subtitle]*

| Element | Details |
|---------|---------|
| **System** | D&D 5e (2024) |
| **Level** | [X-Y] |
| **Duration** | [X] hours |
| **Type** | [Investigation / Dungeon / Social / Hybrid] |
| **Setting** | [Location/World] |
| **Tone** | [Heroic / Dark / Mystery / etc.] |
| **Hook** | [One-sentence premise for players] |
```

### 4. Write the En Bref Summary

The En Bref appears immediately after the Adventure Card. It tells the GM everything in a structured format:

```markdown
> **📋 En Bref**
>
> [Who] is doing [what] in [where] because [why]. The PCs get involved 
> when [inciting incident]. They'll need to [main objective] while 
> dealing with [main obstacle/antagonist].
>
> **Le twist**: [The complication that makes this interesting]
>
> **Victoire**: [What success looks like]
> **Échec**: [What failure looks like]
```

**Example:**

```markdown
> **📋 En Bref**
>
> Bishop Morvaine confessed to making a deal with the entity beneath 
> Velnaris, offering to help it awaken in exchange for power. Cirelle 
> Noar, a Confessor's Companion at the House of Red Vows, heard this 
> confession three nights ago and fled in terror. She's now in hiding 
> somewhere in the city, carrying a truth that could destroy the Church.
>
> The PCs get involved when Madame Lirael approaches them, seeking help 
> to find Cirelle before she's silenced permanently. They'll need to 
> navigate the Quarter's information economy, locate Cirelle, and decide 
> whether to expose the truth or protect the secret.
>
> **Le twist**: The confession implicates others beyond Morvaine—names 
> Cirelle didn't write down but remembers. Multiple factions want her 
> silenced for different reasons.
>
> **Victoire**: Cirelle is found and protected. The party makes an 
> informed choice about the truth.
> **Échec**: Cirelle is silenced permanently. The conspiracy continues. 
> The party becomes marked as loose ends.
```

### 5. Write Scene Content

Each scene follows a standardized micro-structure (see `references/scene-templates.md`):

**Scene Header:**
```markdown
## Scene [N]: [Evocative Title]
```

**Read-Aloud Box** (Standard format — see `read-aloud-crafter` for the format definitions; sensory, not factual):
```markdown
> *The tavern's low ceiling traps pipe smoke in lazy spirals above 
> scarred wooden tables. Firelight catches the foam of half-empty 
> tankards, and somewhere in the back, dice clatter against a 
> copper cup.*
```

**GM Section:**
- **Stakes**: One sentence explaining what PCs need here
- **NPCs Present**: Names + immediate attitude
- **Events**: What can happen (combat, negotiation, discovery)
- **Clues Available**: What can be found and how (with three methods each)

**Skill Check Table** (essential for usability):
```markdown
| Check | DC | Success | Failure |
|-------|-----|---------|---------|
| Persuasion (witness) | 12 | Learn Cirelle's direction | Witness is vague |
| Investigation (chamber) | 14 | Find hidden letter | Letter remains hidden |
| Insight (NPC) | 12 | Realize NPC is lying | NPC seems trustworthy |
```

**Key principle**: Failure should complicate, not block. Every failed check should have a consequence that adds tension without stopping progress.

**Rewards**: What PCs gain, which scenes become available

### 6. Create NPCs with Flash Method

For scenario NPCs, use condensed profiles (see `references/npc-flash-method.md`):

```markdown
### [Name], [Role]
**Appearance**: [One striking visual detail]  
**Manner**: [One behavioral trait for roleplay]  
**Secret/Motivation**: [What drives them]  
**Stats**: [Simple reference: "Guard Captain stats, MM p.X" or inline: (AC 15, HP 32, +5 attack)]
```

For major NPCs requiring full development, invoke the **npc-creator** skill.

### 7. Design Maps and Handouts

**Maps:**
- Provide numbered legend (1, 2, 3...)
- Scene titles must match legend numbers
- Include brief tactical notes if combat expected

**Handouts:**
- Write full text of any in-game documents
- Format as distinct blocks ready for player viewing
- Include physical description (torn edges, bloodstains, etc.)

```markdown
#### Handout: The Threatening Letter

*A crumpled parchment, expensive paper, seal broken*

> Your silence has been noted, and found wanting. The next delivery 
> will not be coin. Sinners' Alley. Moonrise. Come alone.
>
> — V.
```

### 8. Add GM Guidance Boxes

Include "Casus Belli markers" (see `references/casus-markers.md`):

**Ambiance Box:**
```markdown
> **🎭 Ambiance**  
> Play this scene in hushed tones. The NPC is terrified—have them 
> glance at the door frequently. Background: distant thunder or 
> creaking floorboards.
```

**Adaptation Box** (for non-D&D systems):
```markdown
> **🔄 Adaptation**  
> *Call of Cthulhu*: Replace the cultists with Deep One hybrids. 
> The final confrontation becomes a sanity-testing ritual witness 
> rather than combat.
```

**Tactical Box** (for combat):
```markdown
> **⚔️ Tactics**  
> The bandits fight dirty: one grapples while others flank. They 
> flee at 50% casualties. The leader has a hidden dagger for 
> last-resort attacks.
```

### 9. Write Conclusion Section

**Branching Endings** (not just success/failure):

Design 3-4 distinct endings based on player choices, not just success/failure:

```markdown
**Ending A: The Truth Exposed** (If players reveal the conspiracy)
They expose Bishop Morvaine's conspiracy. The city fractures. The Church 
splinters. Cirelle survives but becomes a target. The party gains powerful 
enemies—and powerful allies.
*Consequence*: The city's balance shifts. Corruption spreads. But truth 
is served. The question becomes: was it worth it?

**Ending B: The Secret Protected** (If players hide the truth)
They help Cirelle escape. The city's fragile stability is preserved. 
Bishop Morvaine remains in power. The conspiracy continues.
*Consequence*: The city remains stable. But the entity's influence grows 
unchecked. The party carries the weight of complicity.

**Ending C: The Compromise** (If players negotiate)
They arrange a deal—Cirelle keeps the secret in exchange for protection. 
Bishop Morvaine is blackmailed into changing behavior without exposure.
*Consequence*: Balance is maintained. But everyone involved is compromised. 
The question becomes: are they any better than those they're fighting?

**Ending D: Failure State** (If Cirelle is captured or killed)
They arrive too late. Cirelle is silenced. The party knows the truth but 
cannot prove it. Powerful forces now see them as loose ends.
*Consequence*: The conspiracy continues. The party is marked. They must 
decide whether to continue fighting or flee.
```

**Sequel Hooks:**
Each ending should plant seeds for future adventures:
- New antagonists created by the outcome
- Unresolved threads from the investigation
- Changed relationships with factions
- Consequences that will manifest later

### 10. Create Supporting Materials

**GM Quick Reference** (one page, printed or kept open at the table):
the clocks and what each tick does, where each named NPC is at each
stage of the timeline, and every number the plot depends on (counts,
hours, thresholds, prices). Write it from the finished text, not from
the brief: it doubles as the count reconciliation of the Quality
Checklist.

**"If the PCs break the schedule"** — for every scheduled event the
plot relies on (a meeting, a delivery, a ritual at a set hour), one
short box: what happens if the PCs arrive early, arrive late, or
prevent it.

**Magic box** — the spells and features a party of the stated level
can reasonably have that short-circuit the investigation, heist or
chase (*Speak with Dead*, *Zone of Truth*, *Locate Object*, flight,
teleportation…), and what the scenario does when they are used: give
each one a ruling that keeps the scenario playable.

**Flowchart** (optional). Mermaid renders on screen but not in print
or layout pipelines (DOCX, IDML), where it surfaces as raw code. For
a print product, give the node map as a short scene list ("Scene 3 →
Scenes 4, 5 or 6; all lead to Scene 7") or omit it. Mermaid format
for screen products:
```markdown
```mermaid
flowchart TD
    START([Arrival]) --> A1[Scene 1: Setup]
    A1 --> A2[Scene 2: Investigation]
    A2 --> B1{Choose Path}
    B1 --> B2[Path A]
    B1 --> B3[Path B]
    B1 --> B4[Path C]
    B2 --> C1[Convergence]
    B3 --> C1
    B4 --> C1
    C1 --> D1{Final Choice}
    D1 --> E1[Ending A]
    D1 --> E2[Ending B]
    D1 --> E3[Ending C]
    D1 --> E4[Ending D]
```
```

**Key Location Table:**
```markdown
| Location | Purpose |
|----------|---------|
| **House of Red Vows** | Investigation starting point, sanctuary rules |
| **Iron Rose Tavern** | Neutral ground, information gathering |
| **Cathedral District** | Antagonist's domain, potential confrontation |
```

**Major Encounters Table:**
```markdown
| Encounter | Type | Difficulty |
|-----------|------|------------|
| Information Gathering | Social | Easy-Medium |
| Confronting the Witness | Social/Investigation | Medium |
| Final Confrontation | Social + Optional Combat | Medium-Hard |
```

**GM Prep Checklist:**
```markdown
- [ ] Review setting materials
- [ ] Prepare safety tools for mature content (if applicable)
- [ ] Prepare handouts
- [ ] Decide variable locations based on player choices
- [ ] Review NPC motivations and secrets
- [ ] Prepare consequences for each ending path
```

### 11. Compile Technical Appendix

**Monster/NPC Stats:**
- Full stat blocks for custom creatures
- References for standard monsters: the exact 2024 stat-block name
  (the SRD 5.2.1 name when the product is released under CC-BY), never
  page numbers of a printed book
- Organized by encounter/scene

**Treasure:**
- Itemized loot with values
- Magic item descriptions if homebrew

**Maps:**
- Numbered location key
- Scale if relevant
- Tactical notes

## Integration with Other Skills

### npc-creator
Invoke for major NPCs requiring:
- Full narrative depth (Tier 2-3)
- Complex stat blocks
- Extensive portrayal guidance
- Multiple plot hooks

### faction-creator
Invoke when scenario involves:
- Organizational antagonists
- Political intrigue
- Competing group interests
- Power structure dynamics

### settlement-toolkit-creator
Invoke when scenario requires:
- Detailed location with multiple sites
- Town/city as central setting
- Location-based investigation
- Settlement-scale consequences

## Output Format

Deliver as structured Markdown with:
- Clear header hierarchy (H1 title, H2 scenes, H3 subsections)
- Blockquotes for read-aloud text
- Callout boxes for GM guidance
- Tables for technical data
- Distinct formatting for handouts

## Quality Checklist

Before delivering, verify:

- [ ] Three-clue rule applied to all crucial information
- [ ] Timeline exists showing events without PC intervention
- [ ] Node structure allows non-linear progression
- [ ] Every scene has read-aloud text (Standard format per `read-aloud-crafter`; sensory)
- [ ] All NPCs have flash profiles or full npc-creator treatment
- [ ] Map legend matches scene numbering
- [ ] Handouts are written and formatted
- [ ] Victory and failure conditions defined
- [ ] Sequel hook provided
- [ ] Stats referenced or provided in appendix
- [ ] GM Quick Reference written, one page, from the finished text
- [ ] Every number the plot depends on reconciled: each count, hour and
      threshold has one value, and every mention agrees with it (if the
      text says twelve witnesses, the timeline, the clues and the
      endings all count twelve)
- [ ] Every numbered group is named in full (twelve promised speakers
      means twelve names, not "twelve, including…")
- [ ] Every scheduled event has its "if the PCs break the schedule" box
- [ ] Magic box written for the stated party level
- [ ] Every rule, spell and condition the text cites checked against the
      2024 rules text: what it affects (*Bless* adds to attack rolls and
      saving throws, not ability checks), action type, duration; 2014
      wording labelled as Legacy
- [ ] Length within budget: about 3,750 words per hour of play, so at
      most 15,000 words for a 4-hour one-shot, handouts and appendix
      included. Over budget, cut, or state two sessions on the Adventure
      Card
- [ ] Flowchart, if any, suits the target format (no raw Mermaid in print)

## References

- `references/scene-templates.md`: Complete scene micro-structure with examples for different scene types (investigation, combat, social, exploration)
- `references/npc-flash-method.md`: Quick NPC creation for scenario-scale characters, with examples by archetype
- `references/casus-markers.md`: GM guidance box templates (En Bref, Ambiance, Adaptation, Tactics) with formatting standards

Load references when:
- Needing scene structure examples
- Creating multiple quick NPCs
- Formatting GM guidance boxes
- Ensuring publication-quality output
