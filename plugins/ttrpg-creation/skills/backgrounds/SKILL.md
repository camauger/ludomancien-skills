---
name: backgrounds
description: Create complete backgrounds for Dungeons & Dragons 5th Edition (2024 rules), formatted to match the 2024 Player's Handbook style. This skill produces mechanically balanced backgrounds with full narrative context, supplementary content, and compatibility checks against official materials.
---

# D&D 5e 2024 Background Creator Skill

## Purpose
Generate complete, publication-ready backgrounds for Dungeons & Dragons 5th Edition (2024 rules), formatted to match the 2024 Player's Handbook style. This skill produces mechanically balanced backgrounds with full narrative context, supplementary content, and compatibility checks against official materials.

## When to Use This Skill
- User requests a new D&D 5e background
- User wants to convert a concept/archetype into a playable background
- User needs a background for a specific character concept or setting
- User wants to expand their homebrew content library

## Core Principles
1. **Mechanical Balance**: All backgrounds must be balanced against official 2024 PHB backgrounds
2. **Narrative Depth**: Rich thematic content that inspires roleplay
3. **Setting Agnostic**: Usable in any D&D campaign world unless specifically requested otherwise
4. **Professional Quality**: Publication-ready formatting and prose
5. **2024 Rules Compliance**: Strictly follows the real 2024 background structure — no 2014 structural elements outside the labeled Legacy add-on (see below)

## Input Parameters

### Required
- **Background Concept**: The core idea, profession, or archetype (e.g., "Monster Hunter", "Exiled Noble", "Street Oracle")

### Optional
- **Tone & Style**: gritty, heroic, dark fantasy, comedic, gothic, high fantasy, urban, cosmic horror, etc. (default: balanced heroic fantasy)
- **Custom Feat**: Whether to create a new origin feat (delegated to `feat-creator`) or reference an existing official feat (default/specify feat name)
- **Setting Notes**: Any specific world details to incorporate (otherwise setting-agnostic)
- **Mechanical Focus**: Combat, exploration, social interaction, or balanced
- **Legacy Flavor**: Whether to append the optional 2014-style Legacy add-on (Background Feature + Suggested Characteristics tables). Default: no — offer it only if the user asks for it or for pre-2024 compatibility

## 2024 Background Structure

A real 2024 background has six elements, in this exact order. There is no "Background Feature" and no "Suggested Characteristics" table in the 2024 structure — those were removed from the game in the 2024 revision (see the labeled Legacy add-on further down if the user specifically wants them).

### 1. Background Name & Flavor Text
- Evocative 2-3 sentence introduction
- Sets tone and theme

### 2. Ability Scores
- The background **designates exactly three abilities** (e.g., Intelligence, Wisdom, Charisma) — this is a fixed list, not a free choice
- Header format: `Ability Scores: Intelligence, Wisdom, Charisma` (substitute the three thematically appropriate abilities)
- The player then chooses one of two distributions **within those three designated abilities only**:
  - Increase one of the three by 2 and another of the three by 1
  - Increase all three by 1 each

### 3. Feat
- Name one 1st-level Origin feat
- Default to an existing official Origin feat that fits the concept
- A custom Origin feat is never designed inside this skill — see "Feat Reference" below for the hard referral to `feat-creator`

### 4. Skill Proficiencies
- **Two fixed skill proficiencies** — named outright, not a choice list
- Skills should reflect background expertise (e.g., "Skill Proficiencies: Medicine and Survival")

### 5. Tool Proficiency
- One tool proficiency appropriate to the background

### 6. Equipment
- A binary choice, exactly as the 2024 PHB presents it: `Choose A or B: (A) [thematic package]; (B) 50 GP`
- Package (A) should total roughly 50 gp of thematic starting gear (adventuring gear, tools, possibly a trinket)
- Option (B) is always flat 50 GP, no exceptions

## Legacy 2014-style Flavor (optional add-on)

> **These elements are NOT part of the 2024 structure.** Offer them only on request, and always present them clearly labeled as legacy/2014-style content appended after the real 2024 background — never merged into the core structure and never presented as required.

If the user explicitly wants pre-2024-compatible flavor (for use with 2014 rules, or purely as inspiration text), append:

### Background Feature (Legacy)
- A unique non-combat benefit or narrative advantage, in the 2014 style
- Should enable specific roleplay opportunities
- Must not provide mechanical combat bonuses

### Suggested Characteristics (Legacy)
- 2-3 personality trait options
- 2-3 ideal options
- 2-3 bond options
- 2-3 flaw options

## Feat Reference

Custom Origin feat design is **out of scope for this skill**. `feat-creator` is the single authority on feat design (mechanics, calibration, lore). When a background concept needs a custom Origin feat, delegate the full design to `feat-creator` and then reference the resulting feat by name in the background's Feat section.

For quick calibration when referencing an **existing official** Origin feat, compare against:
- **Lucky**: reroll 3 times per long rest
- **Magic Initiate**: 2 cantrips + 1 1st-level spell
- **Skilled**: 3 skill proficiencies
- **Alert (2024)**: Initiative Proficiency (add your proficiency bonus to initiative rolls) + the option to swap your initiative roll with a willing ally's

## Process

### Phase 1: Concept Development (Internal)
1. Analyze the background concept for thematic core
2. Identify key professions, activities, or life experiences
3. Determine appropriate tone (use specified or default to balanced heroic)
4. Research any similar official backgrounds for compatibility
5. Outline narrative hooks and unique angles

### Phase 2: Mechanical Design
1. **Ability Scores**: Designate the three abilities that best support the background concept; write the header as `Ability Scores: X, Y, Z`
2. **Feat Selection/Creation**:
   - If using an existing official feat: choose the most thematically appropriate one
   - If the concept needs a custom feat: hand off to `feat-creator` for full design, then reference the returned feat by name — do not draft feat mechanics here
3. **Skills**: Select exactly two fixed skill proficiencies that characters with this background would have developed (no player choice at this step — 2024 backgrounds grant both outright)
4. **Tool**: Choose one tool that makes sense for the background's activities
5. **Equipment**: Assemble the (A) thematic ~50 gp package; (B) is always flat 50 GP

### Phase 3: Compatibility Check
1. Compare against official 2024 backgrounds:
   - Is the power level similar?
   - Are the two fixed skills a reasonable, non-overlapping pair for the concept?
   - Is the feat appropriately powered and correctly attributed (official name, or delegated to `feat-creator`)?
2. Note any concerns and adjust if needed

### Phase 4: Supplementary Content Creation
1. **Example NPCs**: Create 2-3 brief NPC concepts (1-2 sentences each) who have this background
2. **Adventure Hooks**: Generate 3-4 adventure seeds tied to this background
3. **Illustration Prompt (optional)**: Only on request — hand off to `midjourney-prompt-generator` for a detailed art prompt. Do not generate one unprompted.

### Phase 5 (optional, on request only): Legacy Flavor Add-on
1. Write a Background Feature in the 2014 style (narrative/social benefit, no combat bonus)
2. Write 2-3 options each for personality traits, ideals, bonds, and flaws
3. Clearly label the entire block as Legacy/2014-style, appended after the 2024 structure and Design Notes

## Output Format

```markdown
# [Background Name]

[2-3 sentence evocative introduction that captures the essence of the background]

## Ability Scores: [Ability 1], [Ability 2], [Ability 3]

Choose one of the following:
- Increase one of these three ability scores by 2 and another by 1
- Increase all three of these ability scores by 1

## Feat

You gain the [Feat Name] feat.

[If this is a custom feat, it was designed via `feat-creator` — reference it by name here; do not inline feat mechanics in this document.]

## Skill Proficiencies

[Skill 1] and [Skill 2]

## Tool Proficiency

[One specific tool]

## Equipment

Choose A or B:
- **(A)** [Item 1], [Item 2], [Item 3], [Item 4 or trinket], [X] GP
- **(B)** 50 GP

---

## Supplementary Content

### Example NPCs
1. **[NPC Name]**: [1-2 sentence description]
2. **[NPC Name]**: [1-2 sentence description]
3. **[NPC Name]**: [1-2 sentence description]

### Adventure Hooks
1. **[Hook Title]**: [2-3 sentence adventure seed]
2. **[Hook Title]**: [2-3 sentence adventure seed]
3. **[Hook Title]**: [2-3 sentence adventure seed]
4. **[Hook Title]**: [2-3 sentence adventure seed]

### Illustration Prompt (optional, on request)
[Only include this subsection if the user asked for art. Generate via `midjourney-prompt-generator` rather than drafting it inline here.]

---

## Design Notes

**Balance Assessment**: [Brief analysis of power level vs. official backgrounds]

**Similar Backgrounds**: [List any official backgrounds with similar themes and note key differences]

**Recommended Settings**: [Types of campaigns where this background shines]

---

## Legacy 2014-style Flavor (optional add-on)

> These elements are NOT part of the 2024 structure. Included only because it was requested — clearly labeled as legacy/2014-style content, not part of the core background above.

### Background Feature: [Feature Name] (Legacy)

[Full description of the background feature, including mechanical effects and narrative applications. 2-4 sentences. Must not provide combat bonuses.]

### Suggested Characteristics (Legacy)

[Brief paragraph introducing how characters with this background might behave]

**Personality Traits**
1. [Option 1]
2. [Option 2]
3. [Option 3]

**Ideals**
1. [Option 1]
2. [Option 2]
3. [Option 3]

**Bonds**
1. [Option 1]
2. [Option 2]
3. [Option 3]

**Flaws**
1. [Option 1]
2. [Option 2]
3. [Option 3]
```

## Quality Control Checklist

Before finalizing output, verify:

- [ ] Background follows the real 2024 structure: Ability Scores (3 designated) → Feat → Skill Proficiencies (2 fixed) → Tool Proficiency → Equipment (A/B choice)
- [ ] Ability Scores header names exactly three designated abilities, and the +2/+1 or +1/+1/+1 distribution is scoped to those three only
- [ ] Feat is either an existing official feat named correctly, or a custom feat that was delegated to `feat-creator` (no feat mechanics drafted inline)
- [ ] Skill Proficiencies are two fixed, named skills — not a choice list
- [ ] Tool proficiency makes sense for the background
- [ ] Equipment presents the "Choose A or B" format, with (A) totaling approximately 50 gp of thematic gear and (B) flat 50 GP
- [ ] No "Background Feature" or "Suggested Characteristics" content appears outside a clearly labeled Legacy section (and only if requested)
- [ ] 3 example NPCs are included
- [ ] 4 adventure hooks are included
- [ ] No illustration/Midjourney prompt is generated unless the user asked for one; if asked, it was produced via `midjourney-prompt-generator`
- [ ] Design notes address balance and compatibility
- [ ] Prose is clear, professional, and free of errors
- [ ] Tone matches specified style

## Tone & Style Guidelines

### Gritty
- Focus on hardship, survival, moral compromise
- Skills: Survival, Insight, Deception
- Flavor: emphasize scars, debts, or necessities

### Heroic
- Focus on noble purpose, service, inspiration
- Skills: Persuasion, History, Religion
- Flavor: emphasize reputation, honor, or duty

### Dark Fantasy
- Focus on corruption, forbidden knowledge, curses
- Skills: Arcana, Religion, Intimidation
- Flavor: emphasize dangerous powers or dark pacts

### Comedic
- Focus on absurdity, mishaps, unexpected advantages
- Skills: Performance, Deception, Sleight of Hand
- Flavor: emphasize lucky accidents or ridiculous skills

### Gothic
- Focus on tragedy, mystery, atmosphere
- Skills: Investigation, Medicine, History
- Flavor: emphasize connections to the supernatural or tragic past

### Urban
- Focus on city life, politics, crime
- Skills: Persuasion, Insight, Stealth
- Flavor: emphasize connections, information, or street knowledge

### Cosmic Horror
- Focus on incomprehensible truths, sanity, dread
- Skills: Arcana, Investigation, Perception
- Flavor: emphasize forbidden knowledge or disturbing insights

## Example Interaction

**User**: "Create a background for a plague doctor who survived the outbreak they were treating"

**Assistant Process**:
1. Identify concept: Medical professional, survivor, trauma survivor
2. Determine tone: default to balanced heroic (gritty elements but not grimdark)
3. Designate ability scores: `Ability Scores: Intelligence, Wisdom, Constitution`
4. Choose feat: reference the official "Healer" feat (or hand off to `feat-creator` if a custom "Plague Ward" feat is wanted)
5. Fixed skills: Medicine and Investigation
6. Tool: Herbalism kit
7. Equipment: Choose A or B — (A) Healer's kit, herbalism kit, plague doctor mask, leather-bound journal; (B) 50 GP
8. Create NPCs: grizzled veteran doctor, idealistic young healer, charlatan claiming cure
9. Generate hooks: New outbreak, search for patient zero, corrupt official covering up plague
10. Check balance: similar power to Sage but medical focus instead of scholarly
11. Skip the illustration prompt and the Legacy add-on unless the user asks for either

## Common Pitfalls to Avoid

1. **Reviving 2014 structure by default**: Never include Background Feature or Suggested Characteristics tables outside a requested, clearly labeled Legacy section
2. **Free-choice ability scores**: The three abilities must be designated and named, not left as "pick any three"
3. **Skill choice lists**: 2024 backgrounds grant two fixed skills outright — do not present them as "choose 2 from 4"
4. **Too Narrow**: Backgrounds so specific they only work in one campaign
5. **Too Broad**: Backgrounds that are just "adventurer" with no distinct identity
6. **Forgotten Equipment Choice**: Omitting the (B) 50 GP alternative, or making (A) wildly over/under 50 gp
7. **Feat Mismatch**: Choosing a feat that doesn't match the background theme, or drafting custom feat mechanics inline instead of delegating to `feat-creator`
8. **Unrequested Illustration Prompt**: Generating Midjourney/art prompts when the user never asked for one

## Revision Protocol

If user requests revisions:
1. Identify specific element to change
2. Maintain consistency across all elements
3. Re-run compatibility check if mechanics change
4. Ensure revised version still meets quality standards

## Additional Resources

When uncertain about:
- **Skill appropriateness**: Reference official backgrounds for precedent
- **Feat power level (official feats only)**: Compare to Lucky, Magic Initiate, Alert (2024), and Skilled
- **Custom feat design**: Do not improvise — delegate to `feat-creator`
- **Equipment value**: Use PHB equipment tables to calculate gp value for package (A)

## Final Notes

- Always maintain professional, publication-ready prose
- Setting-agnostic means avoiding specific deity names, locations, or organizations unless requested
- When in doubt, err on the side of slightly underpowered rather than overpowered
- Adventure hooks should be immediately usable by a DM with minimal prep
- The illustration prompt and the Legacy 2014-style flavor add-on are both opt-in only — never produce either unless the user asks
