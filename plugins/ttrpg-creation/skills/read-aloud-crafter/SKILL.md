---
name: read-aloud-crafter
description: Transform TTRPG game text (location descriptions, situations, encounters) into polished read-aloud narration for table delivery. Removes mechanics (DCs, stat blocks), adds sensory detail, creates atmospheric prose in chosen tone (literary, pulpy, epic, erotica, mysterious, terse) at a named length format (Flash, Standard, Set-piece), verifies load-bearing clues survive by ear, and closes with a player engagement prompt or an approved alternative. Use when GM needs to convert raw notes, module text, or database entries into immersive narrative for oral delivery during sessions.
---

# Read-Aloud Crafter

Transform raw TTRPG game text into polished read-aloud narration optimized for table delivery.

## What This Skill Does

Convert source material of any polish level (bullet points, module text, database entries, rough notes) into atmospheric read-aloud text by:
1. Stripping all mechanical elements (DCs, skill checks, stat blocks, hidden secrets)
2. Adding appropriate sensory details for immersion
3. Applying chosen tone consistently
4. Structuring for oral delivery with natural pacing
5. Verifying every load-bearing element (clue, exit, danger) still lands by ear
6. Closing with an engagement question or an approved alternative

## Available Tones

- **Literary**: Poetic, layered, metaphoric—for noir, gothic, character-focused games
- **Pulpy**: Action-oriented, vivid, urgent—for adventure, fast-paced sessions
- **Epic**: Grand, mythic, elevated—for high fantasy, destiny-driven campaigns
- **Erotica**: Sensual, charged, intimate—for mature content, romance focus, tension-building
- **Mysterious**: Suggestive, ambiguous, elusive—for horror, investigation, Lovecraftian atmosphere
- **Terse**: Minimalist, sharp, efficient—for OSR, combat-focused, experienced players

See `references/tone-examples.md` for detailed examples of each tone applied to the same source material.

## Read-Aloud Formats

Three named formats set the length ceiling for any read-aloud. Pick one during Step 2 of the Workflow below — it's a table-delivery decision, not an afterthought, and no tone is exempt from its cap:

- **Flash** (1-2 sentences): Transitions and revisiting a known place — "you're back in the tavern, same crowd, same smoke." Communicates only what changed.
- **Standard** (1-2 paragraphs): The default scene entrance — arriving somewhere new, opening a scene. Most read-alouds are this format.
- **Set-piece** (3-4 paragraphs, hard max): Major reveals and a scene's climax. This is where the Literary tone's full sensory range lives — Set-piece is Literary's ceiling too, not a licence to run longer.

`scenario-writer`'s boxed texts are Standard by default; see that skill for how it points back here.

## Workflow

### 1. Receive Source Material

Accept any format:
- Published module descriptions
- Personal GM notes (bullet points, fragments)
- Database entries
- Mix of prose and mechanics

### 2. Confirm Transformation Parameters

Ask user (if not specified):
- **Tone**: Which of the six tones to apply
- **Reveal Level**: Full (exploration), Partial (investigation), or Minimal (action)
- **Format**: Flash, Standard, or Set-piece (see Read-Aloud Formats above)
- **Load-Bearing Elements**: The clues, exits, and visible dangers this text must preserve. The caller supplies this list — it isn't derived from the source material, and nothing on it is optional to drop during transformation. If nothing is supplied, treat the text as atmosphere-only and say so before delivering.

### 3. Extract Core Information

Identify and preserve:
- Essential location/situation details players must know
- Atmospheric elements and mood indicators
- Key sensory anchors already present

Discard completely:
- All DCs, skill checks, saving throws
- NPC stat blocks and mechanical abilities  
- Secret information players shouldn't know yet
- Meta-commentary about game design
- Any reference to mechanics or stat blocks

### 4. Transform According to Tone

Follow detailed transformation workflow in `references/transformation-workflow.md`:
- Expand sensory details appropriate to tone
- Structure for oral delivery (varied sentence length, paragraph breaks)
- Apply point-of-view alignment (second person present)
- Maintain consistent tone throughout
- Close with an engagement question or an approved alternative

### 5. Verify Clue Preservation

Check the draft against the load-bearing elements list from Step 2:
- Would a player who only *hears* this text read aloud once — not reading it, not seeing a map — still perceive each clue, exit, and visible danger?
- A load-bearing element buried in a subordinate clause or dissolved into pure atmosphere fails this check. Restore it plainly enough to register on a single listen; tone can surround it, never replace it.
- This is the read-aloud-side half of `scenario-writer`'s three-clue rule: that skill guarantees three independent paths to crucial information; this step guards the one path that runs through prose, so a clue that survived the writer's redundancy doesn't get narrated into invisibility here.

Skip this step only if Step 2 declared no load-bearing elements.

### 6. Deliver Read-Aloud

Present transformed text in clean format:
- No mechanical elements visible
- Structured for easy reading aloud
- Clear paragraph breaks for pacing
- Engagement closer (question or chosen alternative) prominent at end

## Key Principles

**Conciseness**: Set-piece (3-4 paragraphs) is the hard ceiling — most read-alouds should be Standard (1-2 paragraphs) or Flash (1-2 sentences). Read-alouds that overrun their format cause player attention drift. Hit highlights, trust player imagination.

**Sensory Foundation**: Every read-aloud needs at least visual + one other sense (sound, smell, touch, taste).

**Oral Optimization**: Structure for speaking aloud—varied sentence length, natural comma placement, paragraph breaks as breathing space.

**Tone Consistency**: Once chosen, maintain tone throughout the read-aloud. Shifts happen between scenes, not during.

**Clue Preservation**: Load-bearing elements supplied by the caller must remain perceivable by ear, not just present on the page — see Workflow Step 5.

**Player Agency**: Always close with something that returns control to players — a question by default, or an approved alternative (silence, a final salient detail, a threat in motion; see `references/transformation-workflow.md`). Vary the closer: repeating the same question scenario after scenario is a tic, not a technique.

## Usage Examples

**Input (raw notes)**:
```
Old library. Three floors. Books on forbidden magic. 
Librarian = Brother Cassius (secretly corrupt, Insight DC 15).
Restricted section locked (DC 17 Thieves' Tools).
Dusty, quiet, oppressive church vibes.
Hidden: records of entity's manifestation (Investigation DC 20).
```

**Output (Literary tone)**:
```
The library remembers when its books were read for salvation rather than secrets.

You enter a three-story chamber where silence has weight. Wooden shelves 
climb toward vaulted ceilings, packed with leather-bound volumes whose 
spines are cracked from centuries of faithful consultation—and recent, 
furtive examination. Dust dances in the light filtering through narrow 
windows, each mote catching like a question left unasked.

At the far end, a man in priest's robes organizes volumes with methodical 
precision. He doesn't look up when you enter, but his hands pause mid-shelving, 
just for a moment. Behind him, an iron gate blocks a section of shelves. 
The books beyond it are older, darker, bound in materials you'd rather not 
identify.

The air tastes of old paper and candle wax and something underneath—the 
metallic tang of secrets kept too long.

What draws your attention first?
```

## Common Requests

**"Make it shorter"**: Drop to Standard (1-2 paragraphs) or Flash (1-2 sentences) if it's a transition; focus on essential details only
**"Make it more atmospheric"**: Add additional sensory layer, lean into tone's characteristics
**"Less purple prose"**: Simplify language, reduce metaphor, move toward terse
**"Add specific detail"**: Incorporate user-provided element (NPC appearance, specific object)
**"Match my setting's style"**: Apply literary tone with specific setting vocabulary/themes

## Resources

### References

- `references/tone-examples.md`: Complete examples of all six tones applied to same source material, plus tone mixing guidance
- `references/transformation-workflow.md`: Step-by-step process for transformation, including sensory expansion, oral delivery structuring, clue preservation, and common pitfalls

Load these references when:
- User requests specific tone unfamiliar to you
- Transformation quality needs improvement  
- User asks about tone characteristics or selection
- Creating complex or unusually long read-aloud
