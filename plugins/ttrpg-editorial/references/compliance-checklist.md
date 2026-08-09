# Compliance Checklist — Licensing, AI Declaration, Safety, Accessibility

Plugin-level reference. Used by `ttrpg-supplement-reviewer`'s Axis 6
("Publication compliance") and by `ttrpg-publication-director`'s Stage 5b
("Compliance"). Findings from this checklist follow the severity and
verdict vocabulary in `output-contract.md` — do not invent a parallel
scale here.

This checklist audits the *legal and platform-policy* surface of a
product: what it's allowed to say, show, and omit before it goes on
sale. It does not audit prose quality, mechanics, or table utility —
those are the reviewer's Axes 1–4.

**Verdict column meaning:** **Blocking** = the item, if failed, halts
launch (Critical/High severity, per `output-contract.md`); the director
must not skip Stage 5b past it. **Non-blocking** = the item, if failed,
is a launch-quality flag (Medium/Low severity) — note it, recommend a
fix, but it does not by itself gate launch.

**Factual caution embedded throughout:** licence text, platform policy
wording, and threshold percentages change over time and are easy to get
subtly wrong from memory. Where this checklist states a fact with
confidence (e.g., "SRD 5.1 is CC-BY-4.0"), that fact is stable and
well-documented. Where the exact current wording matters (an
attribution string, a platform's current AI-declaration mechanism), the
item is phrased as a **verification instruction** — "confirm the
current text on [source]" — rather than as an asserted quote. Never
paste a remembered attribution string or policy sentence into a
product's front matter as if it were verified; treat it as a draft that
must be checked against the live source before the product ships.

---

## Block 1 — Licensing

Licence compliance is **per-system**. Never assume a licence carries
over from one product to the next just because the studio has shipped
under it before — a licence can be amended, and a product might mix
systems (e.g., a 5e adventure with an OSR conversion appendix) where
each part needs its own check.

### 1.1 — D&D 5e: which SRD, and which licence

| Item | Verdict | Check |
|---|---|---|
| SRD version identified | Blocking | Confirm whether the product's mechanical content derives from **SRD 5.1** (the 2014-ruleset reference document) or **SRD 5.2** (the 2024-ruleset reference document, covering the revised 2024 rules). SRD 5.2 is released under **CC-BY-4.0** only. SRD 5.1-era content has **two valid licensing paths**: the re-released **CC-BY-4.0** version, or the original **OGL 1.0a** (still a valid instrument for content published under it — do not assume it was revoked). Identify which instrument the product actually uses, then audit that instrument's own terms — do not default to assuming CC-BY-4.0 for an SRD 5.1 product without checking which licence the creator actually operated under. These are different documents with different rules text — a product cannot silently blend content across SRD versions without tracking which parts came from which SRD and which licence covers them. |
| Attribution present, per the instrument in use | Blocking | CC-BY-4.0 requires attribution to the licensor; OGL 1.0a has its own distinct attribution/notice requirements (Section 15 copy-of-license text). The product must carry the attribution notice **for whichever instrument it actually uses** — a CC-BY notice does not satisfy an OGL 1.0a product's requirements or vice versa. **Verify the current required wording on the relevant licence's own page before publishing** — do not reuse a remembered attribution string from an older product without re-checking it against the specific SRD version and licence in use, since exact suggested text has changed before. |
| No Wizards/D&D trade dress | Blocking | The SRD licences (CC-BY-4.0 or OGL 1.0a) cover the *rules text* only — neither grants any right to Wizards' trademarks, logos, or trade dress. A "5e-compatible" or "5e 2024-compatible" listing must not use the D&D logo, the Wizards of the Coast logo, the PHB/DMG/MM cover style, or any trademarked setting names (Forgotten Realms proper nouns, etc.) unless separately licensed. Flag any cover art, interior page furniture, or product title that echoes official branding closely enough to imply endorsement. |
| Compatibility statement is accurate | Blocking | If the listing says "compatible with D&D 5e," keep two separate instruments straight and verify each independently: (1) the SRD's copyright licence (CC-BY-4.0 or OGL 1.0a, per above) governs the rules *text* and requires only that licence's own attribution notice — neither licence itself mandates a specific trademark disclaimer sentence; (2) using Wizards' trademarks in a compatibility statement (the D&D name, "5e" as a trademark term, any logo) is governed separately by Wizards' current trademark / fan-content policy, not by the SRD licence. **Verify Wizards' current trademark/fan-content policy directly on Wizards' site before publishing any compatibility statement** — do not assert or reuse a specific disclaimer sentence from memory or from another product's boilerplate; confirm what that policy currently requires (if anything) and phrase the statement accordingly. |

### 1.2 — Pathfinder 2e: ORC + Paizo policy

| Item | Verdict | Check |
|---|---|---|
| ORC License identified | Blocking | PF2e third-party content is published under the **ORC License** (Open RPG Creative License), a system-agnostic open licence Paizo helped commission specifically to be independent of any single publisher's discretion. Confirm the product states which licence its PF2e content is released under and includes the ORC License's required notice. |
| Paizo Community Use / compatibility policy | Blocking | Separately from the ORC License (which covers the *rules text*), using Paizo's trademarks (the Pathfinder name, logo, setting proper nouns like Golarion) is governed by **Paizo's own Community Use Policy**, not the ORC License. **Verify the current Community Use Policy on Paizo's site before claiming "Pathfinder 2e compatible"** — its terms (what compatibility badge language is allowed, what trade dress is off-limits) are policy, not licence text, and can be updated by Paizo unilaterally. |
| No conflation of ORC and Paizo trademark rules | Non-blocking | A common error: assuming the ORC License itself grants rights to use the word "Pathfinder" or Paizo's logo. It does not — that permission (if any) comes only from the separate Community Use Policy. Flag any product that treats the two as one licence. |

### 1.3 — OSR / third-party systems: read the licence, don't assume it

| Item | Verdict | Check |
|---|---|---|
| Source licence identified per system | Blocking | OSR products frequently build on a specific ruleset with its **own** licence — B/X retro-clones typically rely on the OGL (in whichever version the base product used) or a system-specific open licence; **Shadowdark** ships its own licence separate from the OGL. Never assume a licence used for one OSR product (or for a 5e product) automatically applies to a different OSR base system. Identify the exact base ruleset and its exact current licence before drafting the product's legal page. |
| Licence terms read directly, not inferred | Blocking | Do not carry forward "how another OSR product handled it" as a substitute for reading the actual licence text for *this* product's base system. Terms on attribution wording, allowed derivative scope, and required notices differ system to system and can differ between versions of the same licence. **Flag for the author to confirm the specific licence text of the specific base ruleset used**, rather than asserting compliance from pattern-matching to a different system. |
| Multi-system products track licences separately | Blocking | If a product includes conversion notes or dual-statted content across systems (e.g., 5e + Shadowdark), each system's licensed content must satisfy that system's own licence independently — passing 5e's SRD terms does not satisfy Shadowdark's licence, and vice versa. |

---

## Block 2 — AI Declaration

This is the axis with the most direct commercial risk for an
AI-assisted house: DriveThruRPG requires creators to disclose the use
of AI-generated content in a listing, and a listing that fails to
declare it can be pulled from sale.

| Item | Verdict | Check |
|---|---|---|
| AI use identified honestly | Blocking | Before evaluating the listing, establish plainly whether the product used AI-generated text, AI-generated art, or AI-assisted editing in any component that DriveThruRPG's policy treats as disclosable. Do not let ambiguity ("mostly human-edited") stand in for a clear yes/no per component (text vs. cover art vs. interior art). |
| Listing declares AI content where used | Blocking | If **any** disclosable AI-generated content is present, the listing must carry DriveThruRPG's AI-content declaration. **Verify the current mechanism and required wording on DriveThruRPG's own AI-content policy page before publishing** — platform mechanisms for this (a checkbox, a required tag, a description-field disclosure) are the kind of platform-UI detail that changes without notice, so do not rely on a remembered process from a prior product cycle without re-checking it against the live listing flow. |
| Declaration matches actual content, not just cover art | Blocking | A common failure mode: declaring AI use for cover art but not for AI-generated interior text (or vice versa). The declaration must cover every disclosable component, not just the most visible one. |
| Non-declaration = launch blocker | Blocking | If the audit finds disclosable AI content and the listing has no declaration, this is a **Critical** finding per `output-contract.md` — it is not a "polish before next update" item. The product should not launch until the declaration is added, because the platform can pull an already-live listing found to be non-compliant, which is a worse outcome (lost sales history, badge reset) than a pre-launch delay. |

---

## Block 3 — Safety

Expected baseline for any 2026 TTRPG release, and non-optional for a
mature-register catalogue.

| Item | Verdict | Check |
|---|---|---|
| Structured content warnings present | Blocking (mature content) / Non-blocking (all-ages content, as a polish recommendation) | The product should carry an explicit, itemized content-warning section (not just a vague "mature themes" tag) — naming the specific categories present: violence level, sexual content, specific triggering themes (e.g., self-harm, abuse, addiction) actually depicted. Generic warnings that don't name what's inside fail this check even if a warning section technically exists. |
| Lines & veils / safety tools referenced | Blocking (mature content) / Non-blocking otherwise | For content with mature or intense themes, the product should point the GM to (or itself provide) safety tools — Lines & Veils, the X-Card, Script Change, a session-zero consent checklist, or an equivalent. A mature-content supplement that never mentions how a table might manage the intensity of its own material is a gap the reviewer should flag as blocking, not a nice-to-have. |
| Warnings placed where they'll be seen | Non-blocking | Content warnings belong on the product page/listing *and* inside the document itself (typically front matter, before the content they describe) — not buried in an appendix or only in a forum post. Flag if warnings exist only in one location. |
| Warnings match content, not boilerplate | Non-blocking | If a template content-warning block was copy-pasted from a different product without adjusting to what's actually inside, flag the mismatch. A copied boilerplate that lists warnings for content the product doesn't contain (or omits warnings for content it does contain) undermines trust in the whole disclosure. |

---

## Block 4 — Accessibility

| Item | Verdict | Check |
|---|---|---|
| PDF is tagged | Blocking (commercial release) / Non-blocking (personal/community use) | The delivered PDF should be a tagged PDF (structural tags for headings, reading order, alt text carrier) rather than a flat image-based or untagged export, so screen readers can parse it. Flag if the production pipeline (e.g., a straight print-to-PDF from a layout tool without tag export enabled) is known to skip this step. |
| Bookmarks / navigation present | Non-blocking | A PDF of any meaningful length (roughly 10+ pages) should ship with a bookmark panel mirroring the table of contents, so both sighted and assistive-tech readers can jump to sections without paging through linearly. |
| Contrast meets a readable minimum | Non-blocking (flag as Medium if visibly failing) | Body text against its background should clear a reasonable contrast minimum for sustained reading — flag any layout choice (light gray text on parchment texture, low-contrast color pairings in call-out boxes) that would be hard to read for a low-vision user even if it "looks fine" to the designer at a glance. Treat this as a design-quality flag the reviewer surfaces, not a formal WCAG certification the skill performs. |
| Alt text for maps and key images | Blocking (if the map/image carries information required to run the scene) / Non-blocking (purely decorative art) | Any map or diagram that conveys information a GM needs to run the encounter (room layout, distances, hazard placement) should have alt text describing that information, not just the image's subject ("a dungeon map" is insufficient; "an 8-room dungeon with the entrance at the south end and a trapped corridor connecting rooms 3 and 4" is the right level of detail). Purely decorative or atmospheric art (a cover illustration, a mood piece with no functional information) needs alt text for basic accessibility but isn't a launch blocker if missing. |
| Printer-friendly variant offered | Non-blocking | For products with dense dark backgrounds or heavy full-bleed art, a printer-friendly (light background, ink-conscious) variant PDF is a strong accessibility and usability signal, especially for buyers who print physical reference sheets. Flag its absence as a recommendation, not a blocker, unless the product explicitly markets print-at-home use. |

---

## How the Reviewer and Director Use This

- `ttrpg-supplement-reviewer` Axis 6 runs all four blocks against the
  submitted product and reports per-item findings using this file's
  Blocking/Non-blocking column, translated into the contract's
  Critical/High (blocking) vs Medium/Low (non-blocking) severities for
  the axis's diagnostic, with the axis's own Strong / Adequate / Needs
  Work / Blocking Issue verdict.
- `ttrpg-publication-director` Stage 5b runs this checklist (via the
  reviewer's Axis 6, or standalone if the pipeline scope excludes a
  full Axis 1–6 review) and treats any Blocking finding as a launch
  blocker per the Cross-Stage Synthesis rules in
  `ttrpg-publication-director.md`.
- Items marked "verify the current wording/policy" are **not** to be
  treated as passed by default — the skill or agent running this
  checklist should explicitly prompt the author to confirm the live
  source before marking the item clear, and should report the item as
  open/unverified rather than silently assuming compliance if the
  author hasn't confirmed it.
