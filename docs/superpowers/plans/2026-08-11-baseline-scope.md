# Portée de la baseline 5e-2024 et garde anti-contradiction — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Faire de `5e-2024-baseline.md` l'autorité unique sur le layout du stat block, corriger les trois contradictions actives du `stat-block-validator`, et poser un garde automatisé qui rend toute contradiction future détectable en CI.

**Architecture:** Un nouveau test `scripts/test_canonical_facts.py` codifie huit faits canoniques 2024 et balaie tous les `.md` sous `plugins/`, échouant si un fait est contredit hors contexte autorisé. Les trois fichiers du validateur qui contredisent aujourd'hui la baseline sont corrigés, et sa section « Field Order » — définition concurrente du layout — est remplacée par un pointeur inter-plugin vers la baseline.

**Tech Stack:** Python 3.9 (stdlib uniquement : `re`, `pathlib`, `unittest`, `tempfile`), Markdown.

**Spec (source normative) :** `docs/superpowers/specs/2026-08-11-baseline-scope-design.md`

## Global Constraints

- Python 3.9, **stdlib uniquement** — aucune dépendance tierce (le dépôt en a déjà une de trop en CI, suivi séparé).
- Fichiers de skills et de références en **anglais** ; le CHANGELOG et les READMEs en français.
- `python scripts/validate.py` doit rester à **0 erreur**, avec exactement **4 avertissements** de fraîcheur (`digital-product-evaluator`, les trois skills Midjourney) — ne pas les « corriger ».
- Les trois suites existantes doivent rester vertes : `scripts` (25 tests), `urban-d100-encounters` (21), `ttrpg-playtest-orchestrator` (9).
- Le nouveau test vit dans `scripts/` pour être ramassé par la commande CI existante — **ne pas modifier `.github/workflows/validate.yml`**.
- Discipline héritée de la tâche 24 du plan précédent : un faux positif se corrige en **resserrant le motif ou en documentant l'emplacement légitime**, jamais en faisant taire le hit.
- La baseline **ne bouge pas** : elle reste à `plugins/ttrpg-creation/references/5e-2024-baseline.md` (décision utilisateur — évite de réécrire douze renvois).

---

### Task 1: Le garde anti-contradiction

**Files:**
- Create: `scripts/test_canonical_facts.py`

**Interfaces:**
- Produces: `CANONICAL_FACTS` (liste de `Fact`), `Fact` (dataclass : `fact_id: str`, `forbidden: str`, `rationale: str`, `known_sites: tuple[str, ...]`), `ALLOWED_CONTEXT_MARKERS: tuple[str, ...]`, `scan_text(text: str, fact: Fact) -> list[int]` (numéros de ligne 1-indexés des hits non autorisés), `scan_repo(root: Path) -> list[str]` (messages d'échec formatés). La tâche 4 réutilise `scan_repo` pour la vérification sur l'arbre réel.

- [ ] **Step 1 : Écrire le test qui échoue**

Créer `scripts/test_canonical_facts.py` avec l'en-tête de module (même convention que `scripts/test_validate.py`), puis ces tests **avant** toute implémentation :

```python
#!/usr/bin/env python3
"""Guards the 2024 canonical facts against silent contradiction.

Every fact in CANONICAL_FACTS states something the repo has decided is
true of D&D 5e 2024. Each carries a regex matching the *opposite*
claim. The scan walks every .md under plugins/ and fails when a fact is
contradicted outside an allowed context (a Legacy-labelled block, a rule
naming the pattern in order to forbid it, or a documented known site).

This is the P0 verification greps, made permanent: it catches not only
today's contradictions but the next one.

Run with:
    python -m unittest scripts.test_canonical_facts
"""

from __future__ import annotations

import unittest
from pathlib import Path

from test_canonical_facts_impl import (  # placeholder import, see Step 3
    CANONICAL_FACTS,
    scan_text,
    scan_repo,
)
```

Puis les cas de test :

```python
class ScanTextTests(unittest.TestCase):
    def _fact(self, fact_id):
        return next(f for f in CANONICAL_FACTS if f.fact_id == fact_id)

    def test_bare_contradiction_is_flagged(self):
        fact = self._fact("lair-regional-dropped")
        text = "| Lair Actions | Standard for major bosses | |\n"
        self.assertEqual(scan_text(text, fact), [1])

    def test_legacy_marker_on_same_line_allows(self):
        fact = self._fact("lair-regional-dropped")
        text = "| Lair Actions (Legacy) | Standard for major bosses | |\n"
        self.assertEqual(scan_text(text, fact), [])

    def test_legacy_marker_three_lines_above_allows(self):
        fact = self._fact("lair-regional-dropped")
        text = (
            "## Legacy options\n"
            "\n"
            "\n"
            "| Lair Actions | Standard for major bosses | |\n"
        )
        self.assertEqual(scan_text(text, fact), [])

    def test_legacy_marker_four_lines_above_does_not_allow(self):
        fact = self._fact("lair-regional-dropped")
        text = (
            "## Legacy options\n"
            "\n"
            "\n"
            "\n"
            "| Lair Actions | Standard for major bosses | |\n"
        )
        self.assertEqual(scan_text(text, fact), [5])

    def test_negation_allows(self):
        fact = self._fact("no-surprise-round")
        text = "There is no surprise round in 2024.\n"
        self.assertEqual(scan_text(text, fact), [])

    def test_rule_naming_the_pattern_allows(self):
        fact = self._fact("attack-roll-syntax")
        text = "`Melee Weapon Attack:` — flag as legacy 2014 syntax.\n"
        self.assertEqual(scan_text(text, fact), [])


class FactsTableTests(unittest.TestCase):
    def test_every_fact_id_is_unique(self):
        ids = [f.fact_id for f in CANONICAL_FACTS]
        self.assertEqual(len(ids), len(set(ids)))

    def test_every_fact_has_a_rationale(self):
        for fact in CANONICAL_FACTS:
            self.assertTrue(fact.rationale.strip(), fact.fact_id)

    def test_every_baseline_delta_has_a_guard(self):
        """Adding a 2024 delta to the baseline without writing its guard
        must fail: the doc and the guard cannot drift apart."""
        baseline = (
            Path(__file__).resolve().parents[1]
            / "plugins" / "ttrpg-creation" / "references"
            / "5e-2024-baseline.md"
        )
        text = baseline.read_text(encoding="utf-8", errors="replace")
        section = text.split("## 6. 2024 Deltas")[1]
        bullets = [
            line for line in section.splitlines()
            if line.startswith("- **")
        ]
        sourced = [f for f in CANONICAL_FACTS if f.from_baseline_delta]
        self.assertEqual(
            len(bullets), len(sourced),
            f"baseline section 6 has {len(bullets)} deltas but "
            f"{len(sourced)} facts are marked from_baseline_delta",
        )


class RealRepoTests(unittest.TestCase):
    def test_repo_has_no_unguarded_contradiction(self):
        root = Path(__file__).resolve().parents[1]
        failures = scan_repo(root)
        self.assertEqual(failures, [], "\n" + "\n".join(failures))
```

- [ ] **Step 2 : Exécuter le test pour vérifier qu'il échoue**

Run : `python -m unittest scripts.test_canonical_facts`
Expected : FAIL avec `ModuleNotFoundError: No module named 'test_canonical_facts_impl'` — l'implémentation n'existe pas encore. C'est la preuve RED : noter la commande et la sortie dans le rapport.

- [ ] **Step 3 : Écrire l'implémentation dans le même fichier**

Remplacer l'import placeholder par l'implémentation, en tête du même fichier (un seul fichier, comme `test_checks.py` du plan précédent regroupe ses helpers). Structure :

```python
import re
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Fact:
    fact_id: str
    forbidden: str          # regex détectant l'affirmation CONTRAIRE
    rationale: str
    from_baseline_delta: bool = False
    known_sites: tuple = ()  # chemins relatifs légitimes, commentés


# Un hit est autorisé si l'un de ces marqueurs apparaît sur sa ligne ou
# dans les 3 lignes qui précèdent. Couvre les blocs Legacy, les
# négations ("there is no surprise round") et les règles qui nomment un
# motif pour l'interdire ("flag as legacy").
ALLOWED_CONTEXT_MARKERS = (
    "legacy", "2014", "flag as", "forbidden", "avoid",
    "no longer", "dropped", "there is no", "instead of",
    "not 2024", "pas 2024",
)

CONTEXT_WINDOW = 3
```

Puis la table des huit faits. Les six premiers portent `from_baseline_delta=True` :

```python
CANONICAL_FACTS = (
    Fact(
        fact_id="no-surprise-round",
        forbidden=r"surprise round",
        rationale="2024 replaced the surprise round with Disadvantage "
                  "on the surprised creature's initiative roll.",
        from_baseline_delta=True,
    ),
    Fact(
        fact_id="potion-bonus-action",
        forbidden=r"potion[^.\n]{0,40}\b(?:as an|takes an|costs an)\s+Action",
        rationale="2024 makes drinking a potion a Bonus Action.",
        from_baseline_delta=True,
    ),
    Fact(
        fact_id="lair-regional-dropped",
        forbidden=r"(?:Lair Actions?|Regional Effects?)[^\n]{0,60}"
                  r"\b(?:Standard|Required|standard sub-header)",
        rationale="The 2024 Monster Manual dropped lair actions and "
                  "regional effects; they survive only as labelled "
                  "Legacy opt-in content.",
        from_baseline_delta=True,
    ),
    Fact(
        fact_id="immunities-merged",
        forbidden=r"Condition Immunities",
        rationale="2024 merges damage and condition immunities into one "
                  "Immunities line.",
        from_baseline_delta=True,
    ),
    Fact(
        fact_id="additive-budgets",
        forbidden=r"(?:multiplier|multiplicateur)[^\n]{0,40}"
                  r"(?:group size|taille de groupe|number of monsters)",
        rationale="2024 encounter budgets are additive; there is no "
                  "group-size XP multiplier.",
        from_baseline_delta=True,
    ),
    Fact(
        fact_id="three-attitudes",
        forbidden=r"(?:five|5)[- ](?:state|attitude)[^\n]{0,40}"
                  r"(?:ladder|scale|DMG 2024)",
        rationale="2024 defines three attitudes (Friendly, Indifferent, "
                  "Hostile) plus the Influence action.",
        from_baseline_delta=True,
    ),
    Fact(
        fact_id="attack-roll-syntax",
        forbidden=r"(?:Melee|Ranged) Weapon Attack:|to hit with spell attacks",
        rationale="2024 uses *Melee Attack Roll:* / *Ranged Attack "
                  "Roll:*; the 2014 form is the most identifiable tell.",
    ),
    Fact(
        fact_id="scaling-label",
        forbidden=r"At Higher Levels",
        rationale="2024 renamed the scaling header to 'Using a "
                  "Higher-Level Spell Slot'.",
    ),
)
```

Puis les deux fonctions :

```python
def scan_text(text: str, fact: Fact) -> list[int]:
    """Return 1-indexed line numbers where `fact` is contradicted
    outside an allowed context."""
    pattern = re.compile(fact.forbidden, re.IGNORECASE)
    lines = text.splitlines()
    hits = []
    for index, line in enumerate(lines):
        if not pattern.search(line):
            continue
        window_start = max(0, index - CONTEXT_WINDOW)
        window = " ".join(lines[window_start:index + 1]).lower()
        if any(marker in window for marker in ALLOWED_CONTEXT_MARKERS):
            continue
        hits.append(index + 1)
    return hits


def scan_repo(root: Path) -> list[str]:
    """Scan every .md under plugins/ for unguarded contradictions."""
    failures = []
    for path in sorted((root / "plugins").rglob("*.md")):
        rel = path.relative_to(root).as_posix()
        text = path.read_text(encoding="utf-8", errors="replace")
        for fact in CANONICAL_FACTS:
            if rel in fact.known_sites:
                continue
            for line_no in scan_text(text, fact):
                failures.append(
                    f"{rel}:{line_no}: contradicts '{fact.fact_id}' — "
                    f"{fact.rationale}"
                )
    return failures
```

- [ ] **Step 4 : Exécuter les tests unitaires (hors dépôt réel)**

Run : `python -m unittest scripts.test_canonical_facts.ScanTextTests scripts.test_canonical_facts.FactsTableTests -v`
Expected : PASS pour les neuf tests de ces deux classes. `RealRepoTests` échouera encore — c'est attendu, la tâche 4 le traite.

Si `test_every_baseline_delta_has_a_guard` échoue, c'est que la baseline §6 n'a pas exactement six puces `- **` : compter à la main et ajuster la table, **jamais** le test.

- [ ] **Step 5 : Commit**

```bash
git add scripts/test_canonical_facts.py
git commit -m "feat(scripts): canonical-facts guard against 2024 contradictions"
```

---

### Task 2: Corriger les trois contradictions du validateur

**Files:**
- Modify: `plugins/ttrpg-editorial/skills/stat-block-validator/SKILL.md:121`
- Modify: `plugins/ttrpg-editorial/skills/stat-block-validator/references/action-economy-audit.md:28,43,58,74`
- Modify: `plugins/ttrpg-editorial/skills/stat-block-validator/references/stat-block-format-2024.md` (sections « Lair Actions », « Regional Effects », « Mythic Actions »)

**Interfaces:**
- Consumes: rien de la tâche 1 — cette tâche est indépendante et peut être relue seule.
- Produces: un arbre où le fait `lair-regional-dropped` n'est plus contredit dans `ttrpg-editorial`.

- [ ] **Step 1 : Corriger la table des sous-en-têtes du SKILL.md**

`SKILL.md:121` lit aujourd'hui :

```markdown
| Lair Actions / Regional Effects / Mythic Actions (if any) | Standard sub-headers |
```

Le remplacer par :

```markdown
| Lair Actions / Regional Effects / Mythic Actions (if any) | Legacy, opt-in only — the 2024 Monster Manual dropped all three. Validate them when present; never flag their absence. See `../../../ttrpg-creation/references/5e-2024-baseline.md` section 6. |
```

- [ ] **Step 2 : Corriger les tables par tier de l'audit d'économie d'action**

Les quatre lignes `| Lair Actions | … |` (28, 43, 58, 74) attendent aujourd'hui des lair actions par tier, la dernière disant « Standard for major bosses ». Remplacer la colonne d'attente des quatre par la même valeur :

```markdown
| Lair Actions | Legacy, opt-in — absence expected in 2024 | |
```

Puis, juste sous chaque table, ajouter une fois la note (elle peut être factorisée en tête de section si les quatre tables se suivent) :

```markdown
> Lair actions and regional effects are Legacy 2014 content. A 2024
> stat block that has none is correct — never report their absence as
> an action-economy defect.
```

- [ ] **Step 3 : Étiqueter les sections dédiées du fichier de format**

Dans `stat-block-format-2024.md`, les en-têtes `## Lair Actions`, `## Regional Effects` et `## Mythic Actions (Tier 4 only)` deviennent respectivement :

```markdown
## Lair Actions (Legacy, opt-in)
## Regional Effects (Legacy, opt-in)
## Mythic Actions (Legacy, opt-in — Theros 2020, absent from the 2024 corpus)
```

Ajouter sous chacun la phrase : `The 2024 Monster Manual dropped this block. Validate its internal format when a submitted stat block contains one; never require it.`

**Ne pas supprimer ces sections** : le validateur doit savoir valider un bloc Legacy qu'un utilisateur lui soumet.

- [ ] **Step 4 : Vérifier**

Run : `python -m unittest scripts.test_canonical_facts.RealRepoTests`
Expected : les échecs `lair-regional-dropped` situés dans `ttrpg-editorial/skills/stat-block-validator/` ont disparu. D'autres échecs subsistent (tâche 4) — c'est attendu.

Run : `python scripts/validate.py`
Expected : `OK 4 warning(s), no errors.`

- [ ] **Step 5 : Commit**

```bash
git add plugins/ttrpg-editorial/skills/stat-block-validator/
git commit -m "fix(ttrpg-editorial): lair/regional/mythic are Legacy opt-in, never required"
```

---

### Task 3: Le validateur renonce au layout et pointe vers la baseline

**Files:**
- Modify: `plugins/ttrpg-editorial/skills/stat-block-validator/references/stat-block-format-2024.md:8-71` (section « Field Order (Required) », jusqu'au séparateur `---` qui précède « ## Field Syntax »)

**Interfaces:**
- Consumes: `plugins/ttrpg-creation/references/5e-2024-baseline.md` section 5 (« MM 2024 Stat Block Layout ») — l'autorité sur l'ordre et la présence des champs.
- Produces: un fichier de format qui ne définit plus que la syntaxe *interne* des champs.

- [ ] **Step 1 : Remplacer la section Field Order par un pointeur**

Supprimer entièrement la section `## Field Order (Required)` (de la ligne 8 jusqu'au `---` qui précède `## Field Syntax`) et la remplacer par :

```markdown
## Field Order — see the shared baseline

The canonical field order and the presence rules for a 2024 stat block
live in
`../../../ttrpg-creation/references/5e-2024-baseline.md`, section 5
(« MM 2024 Stat Block Layout »). That file is the single authority: it
is what `monster-creator` generates against, so validating against a
second definition here is how the two drift apart.

This file covers only what the baseline does not: the internal syntax of
each field, the trait and action templates, the French vocabulary, and
the self-test. When the baseline and this file appear to disagree about
field order or presence, **the baseline wins** — and that disagreement is
a bug to report, not a judgement call.

Two consequences worth stating, because the previous local definition
got them wrong:

- **Habitat and Treasure are not stat block fields.** `monster-creator`
  emits them as narrative prose under Lore and Ecology. A stat block
  without them is correct.
- **Lair Actions, Regional Effects and Mythic Actions are Legacy
  opt-in**, never required sub-headers (baseline section 6).

---
```

Le chemin `../../../ttrpg-creation/references/5e-2024-baseline.md` est résolu correctement par `check_referenced_files` : depuis `plugins/ttrpg-editorial/skills/stat-block-validator/`, trois niveaux remontent à `plugins/`. Vérifié avant écriture de ce plan.

- [ ] **Step 2 : Vérifier que le pointeur résout et que rien ne redéfinit le layout**

Run : `python scripts/validate.py`
Expected : `OK 4 warning(s), no errors.` — si le chemin était faux, `check_referenced_files` le signalerait en **erreur**, ce qui est précisément le filet.

Run : `grep -n "Field Order (Required)\|Habitat — biome\|Treasure — tier" plugins/ttrpg-editorial/skills/stat-block-validator/references/stat-block-format-2024.md`
Expected : aucune sortie — l'ancienne définition et ses champs Habitat/Treasure ont disparu.

- [ ] **Step 3 : Commit**

```bash
git add plugins/ttrpg-editorial/skills/stat-block-validator/references/stat-block-format-2024.md
git commit -m "refactor(ttrpg-editorial): validator defers field order to the shared baseline"
```

---

### Task 4: Vert sur l'arbre réel

**Files:**
- Modify: `plugins/ttrpg-editorial/skills/adventure-converter/references/5e-to-osr-translation.md:66-76`
- Modify: `plugins/ttrpg-editorial/skills/adventure-converter/references/5e-to-pf2e-mapping.md:324,335`
- Modify: `scripts/test_canonical_facts.py` (uniquement si un emplacement légitime doit être documenté dans `known_sites`)

**Interfaces:**
- Consumes: `scan_repo` de la tâche 1.
- Produces: `RealRepoTests` au vert — la preuve que les corrections des tâches 2 et 3 sont complètes.

**Note de périmètre :** la spec excluait `adventure-converter` (suivi n°2). Le garde le tire nécessairement, mais **seulement sa part « contradiction »** : deux fichiers, listés ci-dessous. Le reste du suivi n°2 — « 13 classes PHB 2024 » avec l'Artificier, le multiplicateur XP présenté comme du 5e — n'est pas couvert par les huit faits et reste hors périmètre.

- [ ] **Step 1 : Lancer le garde et lister les échecs restants**

Run : `python -m unittest scripts.test_canonical_facts.RealRepoTests`

Échecs attendus, prédits avant écriture de ce plan :

- `5e-to-osr-translation.md:73` — `Scimitar. Melee Weapon Attack: +4 to hit, reach 5 ft., one target.` dans un bloc `### 5e Stat Block` non étiqueté.
- `5e-to-pf2e-mapping.md:324` — `- **5e:** Cast a spell at a higher slot to gain "At Higher Levels"`
- `5e-to-pf2e-mapping.md:335` — `4. Document if "At Higher Levels" → "Heightened" conversion`

Si d'autres échecs apparaissent, les traiter avec la même discipline : **corriger le contenu**, ou documenter l'emplacement dans `known_sites` avec un commentaire justifiant pourquoi il est légitime. Ne jamais élargir un motif pour faire taire un hit.

- [ ] **Step 2 : Étiqueter le stat block source de la conversion OSR**

Ce bloc illustre volontairement la **source** d'une conversion. Le problème n'est pas qu'il soit en 2014, c'est qu'il ne le dise pas. Modifier son en-tête et ajouter la mention :

```markdown
### 5e Stat Block (2014-era source example — Legacy syntax, shown as input)
```

- [ ] **Step 3 : Corriger les deux mentions de « At Higher Levels »**

Le mapping PF2e cite « At Higher Levels » comme le terme 5e courant ; c'est l'étiquette 2014. Les deux lignes deviennent :

```markdown
- **5e:** Cast a spell using a higher-level slot to gain its
  "Using a Higher-Level Spell Slot" effect (the 2014 books call this
  "At Higher Levels")
```

et

```markdown
4. Document the "Using a Higher-Level Spell Slot" → "Heightened"
   conversion (2014 sources label it "At Higher Levels")
```

Dans les deux cas la mention 2014 subsiste — elle est légitime et sera autorisée par le marqueur de contexte `2014` sur la même ligne.

- [ ] **Step 4 : Vérification complète**

```bash
python -m unittest scripts.test_canonical_facts -v
python -m unittest discover -s scripts -p "test_*.py"
python -m unittest discover -s plugins/ttrpg-tables/skills/urban-d100-encounters/scripts -p "test_*.py"
python -m unittest discover -s plugins/ttrpg-editorial/skills/ttrpg-playtest-orchestrator/scripts -p "test_*.py"
python scripts/validate.py
```

Expected : le garde au vert ; les suites à 21 et 9 inchangées ; la suite `scripts` passe de 25 à 25 + le nombre de tests du garde ; `validate.py` à `OK 4 warning(s), no errors.`

- [ ] **Step 5 : Preuve que le garde mord**

Réintroduire à la main une contradiction (par exemple remettre `| Lair Actions | Standard for major bosses | |` dans `action-economy-audit.md`), lancer `python -m unittest scripts.test_canonical_facts.RealRepoTests`, constater l'échec avec le bon message fichier:ligne, puis **annuler la modification** (`git checkout -- <fichier>`). Consigner la sortie d'échec dans le rapport : c'est la preuve que le garde n'est pas un test qui passe à vide.

- [ ] **Step 6 : Commit**

```bash
git add plugins/ttrpg-editorial/skills/adventure-converter/ scripts/test_canonical_facts.py
git commit -m "fix(ttrpg-editorial): label the 2014-era conversion source and the 2014 scaling term"
```

---

### Task 5: Release

**Files:**
- Modify: `CHANGELOG.md`
- Modify: `plugins/ttrpg-editorial/.claude-plugin/plugin.json`
- Modify: `.claude-plugin/marketplace.json`

- [ ] **Step 1 : Vérifier les versions courantes avant de bumper**

Run : `python -c "import json; print(json.load(open('.claude-plugin/marketplace.json'))['metadata']['version'])"` et la même chose pour `plugins/ttrpg-editorial/.claude-plugin/plugin.json`. Ne pas supposer les valeurs — les lire.

- [ ] **Step 2 : Bumper**

`ttrpg-editorial` en **MINOR** (le validateur change de contrat : il cesse de définir le layout et cesse d'exiger les lair actions). `marketplace.json` en **MINOR**. `ttrpg-creation` n'est pas modifié par ce plan — ne pas y toucher.

- [ ] **Step 3 : Écrire l'entrée de CHANGELOG**

En français, accents stricts, aucun emoji, style maison (voir les entrées 1.5.0 à 1.7.0). Sections : ce qui change par plugin, puis une sous-section « Pourquoi » expliquant que le validateur du marketplace signalait comme défectueuse la sortie correcte de son propre générateur, que la cause était une seconde définition du layout dans un autre plugin, et que le garde rend désormais cette classe de contradiction détectable en CI plutôt que par relecture.

- [ ] **Step 4 : Vérifier**

Run : `python scripts/validate.py` puis les quatre suites de la tâche 4, étape 4.
Expected : 0 erreur, 4 avertissements, toutes les suites vertes.

- [ ] **Step 5 : Commit**

```bash
git add CHANGELOG.md .claude-plugin/marketplace.json plugins/ttrpg-editorial/.claude-plugin/plugin.json
git commit -m "chore: release - baseline owns the stat block layout, canonical-facts guard"
```

---

## Self-review (fait à la rédaction)

- **Couverture de la spec** : frontière d'autorité → T3 ; contradiction lair/regional/mythic → T2 ; contradiction Habitat/Treasure → T3 (résolue par suppression du Field Order, et consignée explicitement dans le texte du pointeur) ; contradiction syntaxe d'attaque → T4 ; garde et ses huit faits → T1 ; synchronisation doc ↔ garde → T1 step 3 (`from_baseline_delta`) et son test ; discipline anti-faux-positif → contrainte globale + T4 step 1 ; critères de réussite 1 à 5 → T4 step 4 et step 5.
- **Placeholders** : l'import `test_canonical_facts_impl` de T1 step 1 est un placeholder **intentionnel et temporaire**, dont l'unique rôle est de produire l'échec RED ; il est explicitement remplacé au step 3. Aucun autre.
- **Cohérence des types** : `Fact` porte les cinq champs utilisés par `scan_repo` (`fact_id`, `forbidden`, `rationale`, `from_baseline_delta`, `known_sites`) ; `scan_text` renvoie `list[int]` et `scan_repo` `list[str]`, conformément aux appels dans les tests de T1 et à la réutilisation en T4.
- **Ordre** : T2 et T3 sont indépendantes l'une de l'autre et peuvent être relues séparément ; T4 dépend de T1, T2 et T3 ; T5 dépend de tout.
