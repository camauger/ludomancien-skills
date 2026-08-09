# Output Contract — ttrpg-editorial

Plugin-level contract. Every skill in `ttrpg-editorial/skills/` and the
`ttrpg-publication-director` agent read and write this vocabulary. A skill
may extend it (add its own axis labels, its own metrics) but must never
rename or substitute the terms below — the director's per-stage decision
criteria are written against these exact names.

---

## Severities

Used for any per-finding grading (stat block defects, playtest findings,
per-cliché flags, mechanical tics with numeric thresholds, etc.).

| Severity | Meaning |
|---|---|
| **Critical** | Blocks publication. The product cannot ship with this unresolved. |
| **High** | Fix before launch. Significant enough to damage the product or the table experience if shipped as-is. |
| **Medium** | Fix if time allows. Noticeable but not launch-blocking. |
| **Low** | Optional polish. Style or format-level. |
| **Info** | Context only — not an error, a note for the reader. |

Every skill that grades findings reports **counts per severity** (e.g.
`Critical: 0 | High: 2 | Medium: 5 | Low: 3 | Info: 1`) alongside the
individual findings, so the director can aggregate without re-reading
every finding in full.

`stat-block-validator` is the origin of this vocabulary (established in
an earlier remediation pass); every other skill in the plugin aligns to
it rather than inventing a parallel scale.

---

## Skill Verdicts

Used for any skill that produces a single overall readiness judgment
(as opposed to per-finding severities).

| Skill verdict | Director's launch verdict |
|---|---|
| **Ready** | Launch-Ready |
| **Ready with Caveats** | Launch-Ready with Caveats |
| **Conditional** | Conditional |
| **Major Revision** | Major Revision Required |

A skill that emits an overall verdict must use one of the four labels in
the left column, in this exact casing. The director's Cross-Stage
Synthesis maps each stage's verdict to the corresponding right-column
label when composing the final launch verdict — no independent verdict
vocabulary survives past that mapping. The one documented exception is
`ttrpg-playtest-orchestrator`'s Pass 4 verdict, which is a
playtest-specific readiness scale reported *alongside* — not instead of
— the Pass 1 severity counts; see the Per-Skill Nomenclature Crosswalk
below for why it isn't folded into the four labels above.

Per-axis verdicts *within* a multi-axis skill (e.g. `Strong / Adequate /
Needs Work / Blocking Issue`, used by `ttrpg-supplement-reviewer` and
`digital-product-evaluator` for individual axes) are a separate,
skill-local scale — they are not renamed by this contract. Only the
skill's single overall/gate verdict must use the four labels above.

---

## Metrics

### `cliche_density`

Produced by `ttrpg-cliche-buster` in AUDIT mode.

```
cliche_density = (n elements flagged as clichés ÷ n elements audited) × 100%
```

An "element audited" is one distinct content unit examined (one NPC, one
location, one hook, one monster, one encounter). Each flagged cliché
also carries its own severity (Critical–Info, see above) — a "wise old
mentor" that's load-bearing to the plot might be High; a background
tavern-of-departure that never resurfaces might be Low or Info.

### DC clustering threshold — unified at **>50%**

Any check for a single DC value dominating a document's checks uses
**>50%** as the flag threshold. This was previously inconsistent:
`editorial-tic-auditor` (G-N mechanical tics) used >40%, and
`ttrpg-supplement-reviewer` (Axis 2, non-statblock DC calibration) used
>60%. Both now read >50%.

### Counts per severity

Every skill that grades findings (`stat-block-validator`,
`ttrpg-playtest-orchestrator`, `ttrpg-cliche-buster`,
`ttrpg-supplement-reviewer` via its `stat-block-validator` delegation)
reports a per-severity count summary, not just a list of individual
findings. This is what lets the director aggregate Stage 2 + Stage 4
findings into one "Critical: N" line without re-deriving it.

---

## Per-Skill Nomenclature Crosswalk

| Skill | Its own vocabulary | Contract mapping |
|---|---|---|
| `stat-block-validator` | Critical / High / Medium / Low / Info (per finding) | Native — this is the contract's origin |
| `ttrpg-playtest-orchestrator` | Critical / High / Medium / Low / Info (per finding, Pass 1); `Ready to run / Ready with minor fixes / Needs targeted revision / Needs structural revision / Not ready` (Pass 4 verdict) | Findings use the contract severities directly. The Pass 4 verdict is a playtest-specific readiness scale reported alongside — not one of the four skill verdicts — the director reads its Critical/High counts for the pipeline gate. |
| `ttrpg-cliche-buster` | Per-cliché severity (Critical–Info) + `cliche_density` metric | Native — defines the metric above |
| `ttrpg-supplement-reviewer` | Strong / Adequate / Needs Work / Blocking Issue (per axis, Axes 1–6, including Axis 6 Publication Compliance); `Ready / Ready with Caveats / Conditional / Major Revision` (Axis 7 overall verdict) | Axis 7 verdict uses the contract's four skill-verdict labels directly. Axis 2's `stat-block-validator` delegation reports Critical/High/Medium/Low/Info as received, unmodified. Axis 6's compliance findings (per `references/compliance-checklist.md`) translate Blocking/Non-blocking into Critical/High vs Medium/Low. |
| `digital-product-evaluator` | Strong / Adequate / Needs Work / Blocking Issue (per axis); `Ready / Ready with Caveats / Conditional` (launch-readiness summary, pre-launch mode) | Axis verdicts map directly to the director's Stage 7 criteria. The launch-readiness summary uses the contract's skill-verdict labels (this skill has no equivalent of "Major Revision" — a Blocking Issue axis already halts launch). |
| `editorial-tic-auditor` | KEEP / REPLACE / REMOVE (per tic instance); numeric thresholds per tic category | Not a severity/verdict skill — thresholds (esp. G-N DC clustering) align to the contract's >50% figure. |
| `name-revision` | ORIGINAL → REPLACEMENT (rationale) | Not a severity/verdict skill — no mapping needed. |
| `adventure-converter` | Delegates to `stat-block-validator` for any 5e-2024 stat block in the conversion output | Delegated findings use Critical/High/Medium/Low/Info as received. |

---

## What Changed (for context)

Before this contract, the director's decision criteria cited outputs
that no skill produced: a "cliché density %" (cliche-buster produced no
metric), "Critical/High findings" from stat-block-validator (already
fixed in an earlier pass — this contract just makes it official plugin-
wide), "blocking findings" from playtest (playtest emitted
critical/high/medium/low/note, no "blocking" label), and verdicts
"Publish / Conditional / Major Revision / Reject" (the reviewer emitted
`Ready / Almost / Not Yet / Rethink`). This document is the single
source of truth going forward; the director's stage-by-stage decision
criteria are written to cite these exact names.
