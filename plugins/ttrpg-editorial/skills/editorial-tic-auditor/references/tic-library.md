# Tic Library

A catalog of known AI-default stylistic tics, organized by the ten categories defined in
`SKILL.md`'s Tic Taxonomy (S / P / V / D / M / A / R / F / O / G). AUDIT mode cross-checks
every scan against this file; GUARD mode uses it to seed the forbidden-pattern list before
generation.

**Usage rule:** an audit MAY add new entries; never delete an entry — mark it `retired`
instead (add a `**Status:** retired` line under the entry and keep it in place for
historical reference).

Each entry follows this format:

```markdown
### S-DEFAULT — [short pattern name]
- **Pattern:** [one-sentence description, with a minimal example]
- **Detection:** [grep-able signal or count; a numeric threshold]
- **Fix direction:** [direction for the rewrite, never the rewrite itself]
```

---

## S — Structural Tics

### S-DEFAULT — Private Reflection Climax
- **Pattern:** The story's climax or resolution is internal — private reflection — rather
  than an external action or exchange, repeated as the closing gesture across the corpus.
  Example: the story's last beat is the POV character silently processing what just
  happened rather than acting or speaking.
- **Detection:** Map the closing beat (last 1–3 paragraphs) of every story. Flag if ≥ 2
  stories resolve into unspoken internal reflection rather than dialogue, action, or
  external consequence.
- **Fix direction:** Replace resolution with suspension — leave the thread live — or
  replace the private vignette with a public or social consequence.

### S-002 — Direct Address Closing
- **Pattern:** A story's final line breaks toward direct address to the reader (second
  person, rhetorical question, or an implied "you"), used as a closing device rather than
  staying inside the scene.
- **Detection:** Isolate the final sentence of each story. Flag if ≥ 2 stories in the
  corpus end on a direct-address construction.
- **Fix direction:** Close on a concrete image, gesture, or unresolved action native to the
  scene instead of stepping outside the fiction to address the reader.

### S-003 — Recurring Vignette Type
- **Pattern:** A specific scene type (e.g. masturbation, prayer, a letter) recurs as a beat
  in every story regardless of that story's own arc — a schema treated as mandatory rather
  than earned.
- **Detection:** List the scene-types present in each story's skeleton (opening gesture /
  escalation method / climax type / closing gesture, per the S-scan). Flag any vignette
  type appearing in the same structural slot across ≥ 2 stories.
- **Fix direction:** Ask whether the vignette is load-bearing for this specific story; if
  not, substitute a story-native beat that serves the same escalation function through
  different content.

---

## P — Phrasal Tics

### P-DEFAULT — Standalone Refusal/Permission Line
- **Pattern:** A short, functional spoken line used as a beat of refusal, permission, or
  invitation, repeated near-verbatim across stories — e.g. `"Not yet"` delivered as a
  standalone line.
- **Detection:** Collect every short (1–4 word) standalone line of dialogue that functions
  as permission, refusal, or invitation. Flag any exact or near-exact repeat across ≥ 2
  stories.
- **Fix direction:** Replace the functional phrase with a specific object or sensory detail
  native to this story; test whether the replacement would work verbatim in another story —
  if yes, it is still too generic.

### P-002 — Positioning-Instruction Fragment
- **Pattern:** A clipped, fragmentary instruction sequence narrating physical repositioning
  during an intimate scene — e.g. `"Your hip. The angle. Let me—"` — recognizable by its
  fragment-noun-then-trailing-dash shape.
- **Detection:** Extract physical action descriptions that carry mechanical/repositioning
  weight (per the P-scan). Flag near-identical fragment sequences appearing in more than
  one story.
- **Fix direction:** Write the repositioning as a full sentence carrying the character's
  own agency and voice, rather than clipped stage directions.

### P-003 — Involuntary Emotional-State Phrase
- **Pattern:** A short phrase describing an involuntary emotional state (a catch in the
  throat, a held breath) used identically across stories as connective tissue rather than a
  character-specific reaction.
- **Detection:** Extract every phrase describing an involuntary emotional state from the
  P-scan pass. Flag phrases repeated near-verbatim in ≥ 2 stories.
- **Fix direction:** Ground the reaction in the specific scene's stakes and the character's
  voice signature rather than a portable phrase.

---

## V — Syntactic / Verbal Tics

### V-DEFAULT — Correction/Contrast Construction ("Not X — Y")
- **Pattern:** A corrective-contrast structure used as the default device for emotional
  precision: `"Not X — Y."` / `"Not X, exactly, but Y."`
- **Detection:** Extract every sentence matching `Not X — Y` / `Not X, but Y` / `Not X,
  exactly`. Flag any structure appearing > 2× in a single story or > 3× across the corpus.
- **Fix direction:** Try assertion (`"It was Y."`) or a question (`"Was it X?"`) instead of
  the correction; or let the first statement carry ambiguity by omitting the correction
  entirely.

### V-002 — Comparative Diminishment ("Less X than Y")
- **Pattern:** A comparative-diminishment construction used to signal nuance in emotional
  register — `"Less X than Y."` — functioning the same way as the Not-X-Y contrast but with
  comparative grammar.
- **Detection:** Extract every `Less X than Y` sentence during the V-scan pass; count
  alongside the Not-X-Y family since both share the corrective skeleton.
- **Fix direction:** State the emotional register directly and specifically rather than
  triangulating it through comparison.

### V-003 — Em-Dash Pivot for Revelation
- **Pattern:** An em-dash used as the default punctuation pivot immediately before an
  emotional revelation, regardless of scene.
- **Detection:** Count sentences using an em-dash pivot for revelation per story. Flag if
  the device appears at every emotional peak across the corpus.
- **Fix direction:** Try a paragraph break instead of the dash, or remove the
  revelation-marking device entirely and let the statement land plain.

### V-004 — Redundant Intensifier
- **Pattern:** An intensifier stacked onto a verb that is already strong enough on its own —
  `truly felt`, `deeply understood`, `utterly undone`.
- **Detection:** Extract every instance of `truly` / `deeply` / `profoundly` / `utterly`
  modifying a verb of feeling. Flag any structure appearing > 2× in a single story or > 3×
  across the corpus.
- **Fix direction:** Remove the intensifier; the bare verb is almost always stronger.

### V-005 — Hedged Emotion
- **Pattern:** Emotional content hedged rather than stated — `something that might have
  been X` / `what felt like X` — used when the model is uncertain how much to commit.
- **Detection:** Extract every hedge construction (`something`, `somehow`, `almost`, `what
  might have been`) attached to an emotional beat. Flag repeats across stories.
- **Fix direction:** Commit to the emotion directly, or commit to genuine ambiguity through
  action rather than a hedging phrase — hedges are equivocation, not literary ambiguity.

### V-006 — Passive Agency
- **Pattern:** The character's own action is reframed as something that happens to them —
  `she found herself doing X` / `she heard herself say` — removing the character as the
  grammatical agent of her own choice.
- **Detection:** Extract every `[character] found herself/himself` or `heard
  herself/himself` construction. Flag any structure appearing > 2× in a single story or > 3×
  across the corpus.
- **Fix direction:** Restore the character as the grammatical subject and agent of the
  action; only use passive agency where the story genuinely needs the character to be
  surprised by her own behavior.

### V-007 — Correction Structure ("or not only" / "or rather" / "or perhaps")
- **Pattern:** A statement is immediately hedged and re-aimed by a correction clause —
  `or not only` / `or rather` / `or perhaps` — the same corrective reflex as the Not-X-Y
  family, but built as an appended clause instead of a leading contrast.
- **Detection:** Extract every sentence containing `or not only` / `or rather` / `or
  perhaps` used as a mid-sentence correction. Flag any structure appearing > 2× in a single
  story or > 3× across the corpus.
- **Fix direction:** Try omitting the correction and letting the first statement carry
  ambiguity on its own, rather than walking it back with a second clause.

### V-008 — Tricolon List (adj, adj, and adj)
- **Pattern:** A three-item list — three adjectives, or three nouns — used as the default
  way to intensify a description (`quiet, patient, and cruel`).
- **Detection:** Extract every three-item adjective or noun list joined by `and`. Flag any
  structure appearing > 2× in a single story or > 3× across the corpus.
- **Fix direction:** Try a single well-chosen word instead of the triad — specificity beats
  accumulation.

---

## D — Doublon Tics (Inter-Story Duplicates)

### D-DEFAULT — Identical Sensory Specific
- **Pattern:** Two different stories share one hyper-specific sensory detail (a taste, a
  texture, an object) at the same level of particularity — e.g. two characters both having
  ink-stained fingers — which reads as duplication rather than shared theme.
- **Detection:** Build a sensory inventory (taste, smell, texture, color, sound) per story.
  Cross-reference across the corpus. Flag identical specific entries; the more specific the
  detail, the more certain the doublon.
- **Fix direction:** Identify which story has narrative priority for the detail (where it
  does the most narrative work); that story keeps it, all others find a functionally
  equivalent but specifically different detail — same emotional register, different
  sensory content.

### D-002 — Thematic vs. Specific Confusion
- **Pattern:** A doublon is mistaken for permissible thematic resonance, or vice versa —
  e.g. "both characters are defined by their craft" (theme, acceptable) confused with "both
  characters have ink-stained fingers" (doublon, not acceptable).
- **Detection:** For any shared element flagged during the D-scan, test its specificity
  level: if it could be described in one general sentence without invoking a concrete
  sensory image, it is theme; if it requires the same concrete image, it is a doublon.
- **Fix direction:** Keep the thematic resonance; replace only the concrete, specific
  overlap with a different sensory image that serves the same narrative function.

---

## M — Metaphoric Tics

### M-DEFAULT — Heat/Fire Arousal Cluster
- **Pattern:** Heat, fire, and warmth are used as the default vehicle for signaling arousal
  across most or all stories in the corpus, even when each individual metaphor is locally
  original.
- **Detection:** Extract every metaphor used to signal arousal; group by vehicle. Flag if
  heat/fire/warmth dominates (> 3 occurrences across the corpus).
- **Fix direction:** If the literal description is already vivid, cut the metaphor
  entirely; if a metaphor is needed, choose a vehicle from a different sensory domain
  (sound, texture, weight, taste, geometry) instead of a synonym for heat.

### M-002 — Gravity/Pull Attraction Cluster
- **Pattern:** Gravity, pull, and magnetism are used as the default vehicle for signaling
  attraction between characters, across multiple stories.
- **Detection:** Extract every metaphor used to signal attraction; group by vehicle. Flag
  if gravity/pull/magnetic dominates > 3 occurrences across the corpus.
- **Fix direction:** Ask first whether the moment needs a metaphor at all; if so, draw the
  vehicle from a different sensory domain than physics/force imagery.

### M-003 — Drowning/Flooding Overwhelm Cluster
- **Pattern:** Drowning, flooding, and wave imagery are used as the default vehicle for
  signaling emotional overwhelm.
- **Detection:** Extract every metaphor used to signal being overwhelmed; group by vehicle.
  Flag if drowning/flooding/wave dominates > 3 occurrences across the corpus.
- **Fix direction:** Consider a literal, non-metaphorical description of the overwhelm
  first; if a metaphor is kept, source it from outside the water/liquid domain.

---

## A — Anatomical Tics

### A-DEFAULT — Autonomous Hands
- **Pattern:** Hands act as an independent grammatical subject detached from the
  character's intention — `"her hands found his face"` — used as a shortcut for
  involuntary emotion instead of writing the character's interiority.
- **Detection:** Scan every sentence where `hand(s)` is the grammatical subject of an
  involuntary verb (`find`, `trace`, `catch`, `tighten`). Count autonomous body-part
  constructions per story; flag if the story total exceeds 4.
- **Fix direction:** Return agency to the character — `"she touched his face"` — or
  describe the action from the outside without naming the body part at all (`"She was
  gentler than he expected"`).

### A-002 — Throat/Breath Involuntary Reaction
- **Pattern:** The throat or breath acts with autonomous agency to signal a swallowed
  emotion — `"something caught in her throat"` — detached from the character's conscious
  action.
- **Detection:** Scan for `throat` / `breath` as grammatical subject with an involuntary
  verb (`catch`, `hitch`, `stop`). Count per story; flag if the story's total autonomous
  body-part count exceeds 4.
- **Fix direction:** Reserve autonomous throat/breath constructions for moments of genuine,
  story-specific loss of control (shock, dissociation); otherwise attribute the reaction to
  a conscious, described sensation.

### A-003 — Eyes/Lips Autonomous Signal
- **Pattern:** Eyes or lips act as an autonomous grammatical subject to signal arousal or
  connection without the character choosing the movement — `"her lips parted"` as the
  default arousal signal, `"his eyes found hers across the room"` as the default
  connection signal.
- **Detection:** Scan for `eyes` / `lips` as grammatical subject of an involuntary verb
  (`find`, `part`, `catch`). Count per story alongside other autonomous body-part
  constructions; flag if the story total exceeds 4.
- **Fix direction:** Attribute the movement to the character's choice or attention
  (`"she let her lips part"`, `"he searched the room for her"`), or cut the beat and show
  the connection through dialogue or action instead.

---

## R — Rhythmic Tics

### R-DEFAULT — One-Word Paragraph Hammer
- **Pattern:** A single-word paragraph is used as a rhythmic hammer to punctuate an
  emotional peak, reused at every peak-intensity moment across the corpus.
- **Detection:** Identify peak-intensity passages per story; note any one-word paragraph
  used as the terminal beat. Flag if the device recurs at peak moments across ≥ 2 stories.
- **Fix direction:** Merge the one-word beat into the preceding sentence, or delete it and
  let the preceding sentence carry the beat.

### R-002 — Three-Noun Fragment Sequence
- **Pattern:** A rhythm default built from a fragment sequence of three nouns (or
  adjective-noun pairs) used to signal intensity or transition — the "fragment. fragment.
  One word." beat pattern the model reaches for under generation pressure.
- **Detection:** Read peak-intensity passages aloud per story; note fragment sequences.
  Flag if the same three-beat fragment pattern appears at multiple emotional peaks across
  the corpus.
- **Fix direction:** Write one full sentence with a subordinate clause instead — complexity,
  not fragmentation, communicates the intensity.

### R-003 — Slow-Motion Adverb-Weighted Passage
- **Pattern:** A passage slows down a peak-intensity moment by narrating every
  micro-movement, each one weighted with an adverb, stretching a single action across
  several sentences.
- **Detection:** Identify peak-intensity passages per story. Flag any passage that narrates
  ≥ 3 consecutive micro-movements, each carrying its own adverb, as a single beat.
- **Fix direction:** Cut the passage to two or three actions maximum; trust the reader to
  fill in the rest rather than narrating every intermediate motion.

---

## F — Frequency Tics

### F-DEFAULT — High-Frequency Connective Phrase (F-P)
- **Pattern:** A short 2–5 word phrase used as connective/framing tissue across the corpus —
  invisible on a single read but statistically dominant. Priority targets: `"for a
  heartbeat"` / `"her voice was"` / `"as if she"` / `"felt the"` / `"as if he"` / `"seemed
  to"` / `"something in her"` / `"for a moment"`.
- **Detection:** Build a ranked phrase-frequency table (F-scan Step 1). Flag any phrase
  appearing > 5× across the corpus or > 2× within a single story.
- **Fix direction:** Replace the phrase with a scene-specific detail; a phrase this generic
  should be able to be cut outright without loss.

### F-002 — Thematic Word Saturation (F-W)
- **Pattern:** A single word carrying thematic/aesthetic weight recurs at high absolute
  count across the corpus — priority targets: `witness` / `confession` / `surrender` /
  `tender` / `ancient` / `sacred` / `shatter` / `fracture` / `undone` / `ache`, plus any
  word drawn from the project title or a character name that could migrate into prose.
- **Detection:** Count every occurrence of each thematic word (F-scan Step 2). Flag
  anything > 15× corpus, or > 8× within a single story. Distinguish distributed saturation
  (needs global reduction) from concentrated saturation (the owning story keeps priority;
  all others cut).
- **Fix direction:** In the owning story, keep the word where it does the most work; in all
  other stories, substitute a different word or remove the sentence's need for it.

### F-003 — Atmospheric Word Default (F-W)
- **Pattern:** A sensory/setting word recurs as the default atmospheric dressing across the
  corpus — priority targets: `jasmine` / `candlelight` / `velvet` / `stone` / `smoke` /
  `shadow` / `silk` / `silver` / `gold`.
- **Detection:** Count every occurrence of each atmospheric word (F-scan Step 3). Flag
  anything > 10× across the corpus; note concentration by story.
- **Fix direction:** Source atmosphere from the specific setting of this story (period,
  region, culture) rather than the genre's default palette.

### F-004 — Framing Verb Overuse
- **Pattern:** A structurally weak framing-verb construction accumulates invisibly across a
  story — `felt the` / `her voice was` / `as if she/he` / `seemed to` / `looked like` /
  `appeared to`.
- **Detection:** Count per story (F-scan Step 4). Flag if any construction exceeds 5 uses
  per story.
- **Fix direction:** Replace the framing construction with a direct, active statement of
  what is happening; framing verbs distance the reader from the sensation instead of
  delivering it.

---

## O — Opening Structure Tics

### O-DEFAULT — Past-Perfect Duration/State Opening
- **Pattern:** The story's first sentence opens with a past-perfect construction
  establishing duration or state — `"I had worn my cassock for twenty-three years"` /
  `"She had my wife's face"`.
- **Detection:** List only the first sentence of each story; strip content words to the
  grammatical skeleton. Flag if > 2 stories share the `I had [duration/state]` or `She had
  [state]` skeleton.
- **Fix direction:** Open in the scene's present action or a concrete image instead of
  establishing backstory duration/state in the first sentence.

### O-002 — Contrast Recognition Opening
- **Pattern:** The story opens with a contrast-recognition construction — `"I recognized X
  before I recognized Y"` — as the default hook for establishing disorientation or irony.
- **Detection:** Compare first-sentence grammatical skeletons across stories; flag if > 2
  stories share this contrast-recognition shape.
- **Fix direction:** Establish the same disorientation through a concrete sensory detail or
  action rather than the recognition-contrast sentence frame.

### O-003 — Physical Description Opening ("She was [adjective]")
- **Pattern:** The story's first sentence opens by describing the POV or focal character
  with a simple adjective of physical or temperamental state — `"She was [adjective]"`.
- **Detection:** Compare first-sentence grammatical skeletons across stories; flag if > 2
  stories open with a `[Pronoun] was [adjective]` physical/temperamental description.
- **Fix direction:** Open on an action, a sensory detail of the setting, or a line of
  dialogue instead of a static physical-description sentence.

---

## G — Mechanical Tics *(RPG supplements only)*

### G-DEFAULT — DC 15 Default Anchor (G-N)
- **Pattern:** Every moderate check in the supplement defaults to DC 15 regardless of the
  specific task, danger, or NPC involved — the model's equivalent of "Not X — Y" for skill
  checks.
- **Detection:** Build a DC distribution table across the supplement (G-N numerical scan).
  Flag any single DC value appearing in > 50% of checks (unified threshold across
  `ttrpg-editorial` — see `../../../references/output-contract.md`).
- **Fix direction:** Calibrate each DC to the specific task's difficulty and stakes;
  deliberately vary values around the target band rather than defaulting to the mid-point.

### G-002 — Uniform NPC Entry Template (G-S)
- **Pattern:** Every NPC entry follows an identical structural template — same section
  order, same "one secret" field, same count of hooks — regardless of the NPC's narrative
  role.
- **Detection:** Extract the template skeleton of each entry type (NPC, location, faction,
  encounter, magic item) and compare across entries of the same type (G-S structural scan).
  Flag when ≥ 70% of entries share the same section order and section count.
- **Fix direction:** Vary the template deliberately per entry — drop or reorder a field,
  replace a "secret" with a public contradiction — so the structure itself signals what
  kind of NPC this is.

### G-003 — CR/Damage Clustering (G-N)
- **Pattern:** Consecutive encounter entries cluster at the same CR, or multiple distinct
  damage sources in the same section use an identical dice expression (e.g. 2d6+mod),
  producing a flattened difficulty and damage curve.
- **Detection:** Build a CR distribution table and a damage-expression inventory (G-N
  numerical scan). Flag more than 3 consecutive entries at the same CR, or the same dice
  expression used for > 3 distinct sources in one section.
- **Fix direction:** Stagger CR across the encounter sequence deliberately; vary damage
  expressions across sources even when the average damage stays similar.

### G-004 — Resource Uniformity (G-N)
- **Pattern:** A resource count defaults to the same value regardless of the entity's role
  or narrative weight — every legendary creature gets exactly 3 legendary actions, every
  lair gets exactly 3 lair action slots, every NPC of a given tier has the identical skill
  proficiency count.
- **Detection:** Build a resource-count table (legendary action count, lair action slot
  count, skill proficiency count per NPC role) across the supplement. Flag when a resource
  value is identical across all entities that could plausibly differ (different roles,
  different power levels, different narrative weight).
- **Fix direction:** Calibrate resource counts to the specific entity — a weaker legendary
  creature can have 2 legendary actions, a minor lair can have fewer or no lair actions, an
  NPC's proficiency count should track their actual competence, not a template default.
