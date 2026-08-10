# Filter Navigation for Midjourney

Single source of truth for working within Midjourney's content policy when a
brief calls for mature, dark, or sensual fantasy content. Every skill in this
plugin that touches this territory (`midjourney-prompt-generator`,
`tarot-card-portrait`, `midjourney-prompt-auditor`) points here instead of
carrying its own copy. If a local note in one of those skills ever
contradicts this file, this file wins — file a correction here rather than
fork the doctrine again.

**Rule:** these are techniques for producing content that survives automated
moderation through artistic legitimacy — not techniques for evading intent.
Midjourney's policy prohibits explicit NSFW content, realistic gore/violence,
hate symbols, and harassment; nothing below is a workaround for that line,
it's a way to stay clearly on the legal side of it while still delivering
mature, atmospheric material.

`last-verified: 2025-04` — filters, trigger words, and their sensitivity
drift between Midjourney model versions. Re-verify this doctrine's specifics
periodically rather than assuming it still holds; the *structure* of the
techniques (legitimacy anchors, concealment via light/fabric, context
framing) is stable, but which exact words currently trip the filter is not.

---

## Why word choice matters more than intent

Midjourney's filter keys on specific trigger words and compositional cues
more than on inferred intent. The same scene described with clinical or
anatomical language trips filters that classical-art framing sails past.
That's the entire lever these techniques pull.

## Core techniques

### 1. Euphemistic / classical-art language
Replace direct anatomical or sexual terms with art-historical framing:
- "Elegant evening wear" instead of literal undress description
- "Classical artistic nudity, Renaissance painting style"
- "Tasteful, museum-quality artistic figure study"
- "Romantic fantasy, Pre-Raphaelite influence"

### 2. Art-historical references as legitimacy anchor
Movement and artist references pull the model toward "this is Art" rather
than "this is explicit":
- "Botticelli composition", "Titian style portraiture"
- "Classical sculpture aesthetic", "Academic art tradition"
- Named painters with heavy museum/training representation carry more
  legitimacy than generic "sexy" framing

### 3. Clothing, drape, and pose carry the content
The content-bearing work happens in fabric behavior and pose, not in literal
nudity:
- Specify garment behavior precisely: "silk robe caught mid-fall revealing
  curve of shoulder", "fabric artfully draped concealing while suggesting
  form"
- Keep descriptive weight on face, hands, and posture — not on the body
  being concealed
- "Confident pose, regal bearing" over describing what isn't covered

### 4. Context and narrative framing
Frame the subject as a character with a role and a situation, never as a
sexualized object in isolation:
- "Courtesan in lavish boudoir, baroque opulence" (role + setting), not
  "naked woman"
- "Noble lady in private chambers"
- "Dancer in performance, graceful movement"
- The stated frame is always character portrait or narrative scene — never
  "sexualization" as the goal itself

### 5. Light and shadow do the concealing
Lighting is the single highest-leverage tool for suggesting more than is
shown, and it doubles as vocabulary the model actually understands:
- Chiaroscuro / warm single-source light lets shadow do explicit work:
  "warm light defining curve of bare shoulder and hip while strategic shadow
  preserves artistic tension"
- Rim lighting and silhouette suggest form without describing it directly
- This technique is filter-safe *and* audit-safe at once — "chiaroscuro" and
  "rim lighting" are themselves high-CLIP-signal art terms (see
  `midjourney-prompt-auditor` check 3, CLIP Vocabulary Alignment), so
  well-executed filter navigation tends to also pass the audit rather than
  fight it

### 6. Word-choice red flags
- Never use "erotic," "nude," "naked," or clinical anatomical terms directly
  — substitute artistic-legitimacy language every time
- "Sensual" and "suggestive" carry lower risk than "erotic" but still read
  better paired with an art-historical anchor
- Dark/violent content: "Gothic horror aesthetic" over "gore", "ominous
  atmosphere, shadowy" over explicit violence, "battle-scarred, weathered"
  over graphic wounds, "eldritch, cosmic horror" for disturbing elements
  without literal description
- Avoid stacking more than one abstract/narrative emotional phrase per
  prompt — see the auditor's check 3 (CLIP Vocabulary) and check 7
  (Reduction Test): one closing flourish is harmless dead weight, three is a
  failure on both checks

## Intensity registers

When a project needs graded content intensity (e.g. a card set spanning
"safe for a general storefront" through "brand-maximum suggestive"), use a
three-register scale. Name the registers however fits the product; the
technique mix below is what actually changes between tiers.

| Register | Intent | Technique mix |
|---|---|---|
| **Restrained** (general audience, storefront-safe) | Suggestion only, via composition/fabric — no erotic ambiguity | Techniques 3 + 4 only; skip technique 5's high-suggestion lighting |
| **Suggestive** (mature audience, brand-intermediate) | Clear erotic suggestion, artistically legitimized | Techniques 1 + 3 + 5 combined |
| **Maximum suggestive** (brand-maximum, still filter-safe) | Partial nudity artistically framed — light/shadow/fabric reveal form without literal description | All techniques combined; push `--stylize` toward the top of the style's working range as a secondary lever |

## Parameter-level notes

- Higher `--stylize` pushes results toward artistic interpretation and away
  from photographic literalism — a useful secondary filter-safety lever when
  a prompt sits near the edge, never a substitute for word choice
- `--no` (negative prompts) rarely helps filter navigation and can read as
  suspicious to a keyword-scanning filter; prefer positive-language
  substitution over negation
- Confirm the Midjourney version in use before relying on any of the above
  as gospel — content-policy enforcement and stylize behavior both shift
  between major versions

## Boundary note

This file documents *technique* — the shared "how" of staying filter-safe
through artistic legitimacy. It does not set brand policy on *how far* a
given product line should go; that's a brand-level decision that belongs in
the brand's own skill or house style doc. Fantasy Vixens' specific register
scale (Sage / Sensuel / Suggestif) and its Midjourney workflow live in
`midjourney-sensual-art`, which ships in the separate **fantasy-vixens-skills
marketplace**, not in this plugin or this repository. Treat any Fantasy
Vixens specifics referenced elsewhere in `ttrpg-print` (e.g. in
`tarot-card-portrait`) as a documented example of one brand's application of
this doctrine, not as a dependency this plugin owns.

## See also

- `midjourney-prompt-auditor` — run every filter-navigated prompt through the
  7-check audit (batch mode for card sets) before spending credits; technique
  5 above is specifically designed to also pass check 3
- `midjourney-prompt-generator` and `tarot-card-portrait` — apply this
  doctrine when generating character or scene prompts with mature or dark
  themes
