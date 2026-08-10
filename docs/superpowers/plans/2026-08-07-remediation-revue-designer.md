# Remédiation revue designer (P0/P1/P2) — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Exécuter les 21 actions P0/P1/P2 de la revue de designer du 2026-08-07 : restaurer la crédibilité 2024, écrire les références fantômes, normaliser les contrats de sortie, et durcir l'outillage.

**Architecture:** Trois phases séquentielles (P0 crédibilité → P1 contrats → P2 outillage), chacune close par une release (CHANGELOG + bumps semver par plugin). Les corrections sont des éditions de Markdown (SKILL.md + references/), deux nouveaux scripts Python testés, un enrichissement de `validate.py` et une CI.

**Tech Stack:** Markdown, JSON, Python 3 (stdlib uniquement), GitHub Actions. Vérifications : `python scripts/validate.py`, Grep structurel, `py_compile`.

**Spec (constats et valeurs normatives) :** `docs/revue-designer-2026-08-07.md` — le tableau « Conformité 2024 factice » (§2 des maladies) liste chaque erreur avec sa correction. Les valeurs de règles 2024 citées dans les tâches ci-dessous sont normatives et **doivent être reprises telles quelles**.

## Global Constraints

- Langue : SKILL.md et références en **anglais** (langue existante des fichiers) ; plugin `jdr-fr`, CHANGELOG et READMEs en **français** (accents stricts, pas d'emojis) — cf. CONTRIBUTING.md.
- `python scripts/validate.py` doit passer (0 erreur) après chaque tâche.
- Versioning semver **par plugin** ; toute modification substantielle est tracée au CHANGELOG avec son *pourquoi* (style maison).
- Vocabulaire D&D 2024 officiel dans les références mécaniques (Long Rest, Proficiency Bonus, saving throw…) ; syntaxe 2014 interdite hors sections explicitement « Legacy ».
- Aucun nouveau fichier référencé sans exister sur le disque (la maladie n°1 de la revue ne doit pas être réintroduite).

---

## Phase P0 — Restaurer la crédibilité

### Task 1: `tic-library.md` pour editorial-tic-auditor

**Files:**
- Create: `plugins/ttrpg-editorial/skills/editorial-tic-auditor/references/tic-library.md`
- Modify: `plugins/ttrpg-editorial/skills/editorial-tic-auditor/SKILL.md` (section Reference Files : chemin confirmé)

**Interfaces:**
- Produces: entrées de tics identifiées `X-NNN` (préfixe = catégorie S/P/V/D/M/A/R/F/O/G), consommées par les injonctions de cross-check du SKILL.md.

- [ ] **Step 1 : Inventorier les IDs référencés** — Grep `[SPVDMAROFG]-(DEFAULT|[0-9]+)` dans le SKILL.md pour lister chaque entrée que la bibliothèque doit contenir (les scans citent notamment `S-DEFAULT`, `P-DEFAULT`, etc.).

- [ ] **Step 2 : Écrire `tic-library.md`** — une section H2 par catégorie (S Structure, P Phrase, V Vocabulary, D Dialogue, M Metaphor, A Anatomy, R Rhythm, F Frequency, O Opening, G Game-mechanical), chaque entrée au format :

```markdown
### S-DEFAULT — [nom court du pattern]
- **Pattern:** [description en une phrase, avec exemple minimal]
- **Detection:** [signal grep-able ou comptage ; seuil chiffré]
- **Fix direction:** [direction de réécriture, jamais la réécriture elle-même]
```

Contenu initial : reprendre les tics déjà décrits en prose dans le SKILL.md (chaque scan en décrit 3-5) et les formaliser — la bibliothèque démarre avec ~25 entrées réelles, pas des placeholders. Ajouter en tête la règle d'usage : « an audit MAY add new entries; never delete an entry, mark it `retired` ».

- [ ] **Step 3 : Vérifier** — `python scripts/validate.py` passe ; Grep : chaque ID cité par le SKILL.md existe dans la bibliothèque (aucun cross-check vers une entrée absente).

- [ ] **Step 4 : Commit**

```bash
git add plugins/ttrpg-editorial/skills/editorial-tic-auditor/
git commit -m "fix(ttrpg-editorial): write the missing tic-library.md referenced by editorial-tic-auditor"
```

### Task 2: Références de ttrpg-supplement-reviewer + délégation de l'axe 2

**Files:**
- Create: `plugins/ttrpg-editorial/skills/ttrpg-supplement-reviewer/references/brand-profiles.md`
- Create: `plugins/ttrpg-editorial/skills/ttrpg-supplement-reviewer/references/system-mechanics.md`
- Modify: `plugins/ttrpg-editorial/skills/ttrpg-supplement-reviewer/SKILL.md` (axe 2 + liste des références)

**Interfaces:**
- Consumes: `stat-block-validator` (délégation de la validation 5e 2024).
- Produces: profils de marque nommés (`fantasy-vixens`, `ludomancien`, `custom`) consommés par l'axe 5 Brand Alignment.

- [ ] **Step 1 : Écrire `brand-profiles.md`** — trois profils (Fantasy Vixens / Ludomancien / Custom template), chacun : voix (3-5 adjectifs + 2 exemples de phrases conformes/non conformes), registres autorisés, marqueurs de marque (vocabulaire, structures récurrentes), critères de scoring de l'axe 5 (Strong/Adequate/Needs Work/Blocking avec un exemple par verdict). Y inscrire la liste des noms du canon maison publié (source de vérité — inclut « Maren » tant que le catalogue l'utilise, cf. Task 27).

- [ ] **Step 2 : Écrire `system-mechanics.md`** — un protocole court par famille de systèmes (5e 2024 / 5e 2014 / PF2e / OSR / narratif PbtA-FitD) : quoi vérifier (5-8 puces chacun), et pour 5e 2024 une seule ligne : « delegate stat block validation to `stat-block-validator`; this file only covers non-statblock mechanics (DCs, rest economy, treasure placement) ».

- [ ] **Step 3 : Rewrite de l'axe 2 dans le SKILL.md** — supprimer le protocole de validation dupliqué ; le remplacer par : délégation explicite à `stat-block-validator` pour 5e 2024 (un appel par stat block, report des findings dans le rapport d'axe 2), fallback `system-mechanics.md` pour les autres systèmes.

- [ ] **Step 4 : Vérifier + commit** — `validate.py` passe ; Grep : plus aucune mention de `stat-block-validation.md` (le troisième fichier fantôme n'est pas créé, l'injonction est supprimée).

```bash
git add plugins/ttrpg-editorial/skills/ttrpg-supplement-reviewer/
git commit -m "fix(ttrpg-editorial): write missing reviewer references, delegate axis 2 to stat-block-validator"
```

### Task 3: monster-creator — format stat block MM 2024

**Files:**
- Modify: `plugins/ttrpg-creation/skills/monster-creator/SKILL.md` (Step 2 du workflow : layout du stat block ; Step 3 : tiers)
- Modify: `plugins/ttrpg-creation/skills/monster-creator/references/creature-types-and-tags-2024.md` (vocabulaire)

- [ ] **Step 1 : Remplacer le layout 2014 par le layout MM 2024** dans le SKILL.md — le gabarit prescrit devient exactement :

```markdown
**[Name]**
*[Size] [Type] ([tags]), [Alignment]*
**AC** [X]  **Initiative** +[X] ([10+X])
**HP** [X] ([formula])
**Speed** [X ft., ...]
| Ability | Score | Mod | Save | (table des 6 caractéristiques : MOD et SAVE intégrés — plus de ligne « Saving Throws » séparée)
**Skills** ... / **Vulnerabilities** ... / **Resistances** ... /
**Immunities** [damage types, then conditions — one merged line] /
**Gear** ... / **Senses** ... / **Languages** ... /
**CR** [X] (XP [X]; PB +[X])
Attack syntax: "*Melee Attack Roll:* +X, reach 5 ft. *Hit:* Y (dice) damage."
Save syntax: "*Constitution Saving Throw:* DC X … *Failure:* … *Success:* …"
```

Interdits explicites (à lister dans le SKILL) : « Melee Weapon Attack », « Saving Throws » en ligne séparée, « Condition Immunities » séparée, « Challenge X (Y XP) » sans PB intégré.

- [ ] **Step 2 : Rétrograder lair actions / regional effects / mythic actions en « Legacy options »** — Step 3 du workflow : ces blocs deviennent optionnels, précédés de la note « the 2024 MM dropped lair actions and regional effects; offer them as opt-in 2014-style flavor, clearly labeled *Legacy* » ; mythic = « optional design from Theros (2020), absent from the 2024 corpus ».

- [ ] **Step 3 : Purger le vocabulaire 2014 de `creature-types-and-tags-2024.md`** — supprimer « Tribal Warrior », le tag « Any race », les conventions d'alignement par espèce ; noter que le MM 2024 a retiré la plupart des stat blocks humanoïdes d'espèce et le mot « race ».

- [ ] **Step 4 : Vérifier + commit** — Grep : zéro occurrence de `Melee Weapon Attack|Condition Immunities|Challenge [0-9]` hors sections marquées Legacy.

```bash
git add plugins/ttrpg-creation/skills/monster-creator/
git commit -m "fix(ttrpg-creation): monster-creator emits real MM 2024 layout; lair/regional/mythic become Legacy options"
```

### Task 4: monster-creator — table HP réaliste + CR d'exemples corrigés

**Files:**
- Modify: `plugins/ttrpg-creation/skills/monster-creator/references/cr-design-protocol-2024.md`
- Modify: `plugins/ttrpg-creation/skills/monster-creator/references/combat-roles.md`

- [ ] **Step 1 : Table maîtresse à deux colonnes** — dans `cr-design-protocol-2024.md`, transformer la table HP/AC/DPR : colonne A « DMG construction target (2014 method) », colonne B « published-monster median (recommended) ». Pour la colonne B aux CR bas : CR 1/8 ≈ 7–20 PV, CR 1/2 ≈ 20–35, CR 1 ≈ 15–35 (vs 71–85 en colonne A), CR 2 ≈ 40–60 ; à partir de CR ~8 les deux colonnes convergent. Recommander explicitement la colonne B et retirer le « magic +1 » arbitraire du baseline d'attaque CR 1.

- [ ] **Step 2 : Corriger tous les CR d'exemples de `combat-roles.md`** — valeurs officielles : Ogre CR 2, Berserker CR 2, Manticore CR 3, Mage CR 6, Roper CR 5, Mind Flayer CR 7, Adult Brass Dragon CR 13, Vampire CR 13, Stone Giant CR 7. Balayer le fichier entier : chaque créature nommée avec un CR doit porter son CR officiel 2024 (à défaut 2014).

- [ ] **Step 3 : Ajouter le garde-fou économie d'action** — nouvelle sous-section du protocole CR : DPR round 1 (nova) vs moyenne 3 rounds, plafond de burst sur un seul PC, valeur des conditions en « actions ennemies déniées » (préfigure la monnaie partagée de Task 15).

- [ ] **Step 4 : Vérifier + commit** — relire chaque CR cité contre la liste du Step 2.

```bash
git add plugins/ttrpg-creation/skills/monster-creator/references/
git commit -m "fix(ttrpg-creation): realistic HP targets (published-median column) and corrected example CRs"
```

### Task 5: magic-item-creator — tables et règles 2024

**Files:**
- Modify: `plugins/ttrpg-creation/skills/magic-item-creator/SKILL.md`
- Modify: `plugins/ttrpg-creation/skills/magic-item-creator/references/balance-and-power-budgets.md`
- Modify: `plugins/ttrpg-creation/skills/magic-item-creator/references/rarity-and-attunement-guide.md`
- Modify: `plugins/ttrpg-creation/skills/magic-item-creator/references/item-categories-2024.md`

- [ ] **Step 1 : Corriger les raretés de référence** — armure +1 = **Rare**, +2 = **Very Rare**, +3 = **Legendary** ; arme +1 = Uncommon, +2 = Rare, +3 = Very Rare ; Hammer of Thunderbolts = Legendary ; Cloak of the Bat = Rare. Balayer toute table citant un objet officiel et vérifier sa rareté DMG.

- [ ] **Step 2 : Supprimer le système de slots** — retirer « Slot (head, neck…) » du Step 2 du workflow et « max 2 rings » du rings guide ; remplacer par la vraie règle : harmonisation (3 max) + « common sense on worn items; 5e has no body-slot rules ».

- [ ] **Step 3 : « Nine standard categories »** — corriger partout (description frontmatter incluse) « eight » → « nine ».

- [ ] **Step 4 : Prix 2024 + potion Bonus Action** — remplacer les fourchettes 2014 par les valeurs de base DMG 2024 : Common 100 po, Uncommon 400, Rare 4 000, Very Rare 40 000, Legendary 200 000. Ajouter dans le guide consommables : « 2024: drinking a potion is a Bonus Action » et son impact sur la valeur des consommables.

- [ ] **Step 5 : Vérifier + commit** — Grep : `eight standard` → 0 occurrence ; `max 2 rings|slot` → 0 hors note explicative.

```bash
git add plugins/ttrpg-creation/skills/magic-item-creator/
git commit -m "fix(ttrpg-creation): magic-item tables aligned with DMG 2024 (rarities, prices, no body slots, 9 categories)"
```

### Task 6: spell-creator — benchmarks vérifiés

**Files:**
- Modify: `plugins/ttrpg-creation/skills/spell-creator/SKILL.md`
- Modify: `plugins/ttrpg-creation/skills/spell-creator/references/spell-levels-and-tiers-2024.md`
- Modify: `plugins/ttrpg-creation/skills/spell-creator/references/balance-and-anti-patterns.md`

- [ ] **Step 1 : Corriger les benchmarks nommés** — Magic Missile : 3 fléchettes de 1d4+1 **force** (≈ 10,5), +1 fléchette par niveau d'emplacement ; Meteor Swarm : 20d6 feu + 20d6 contondant **par créature** (une seule fois en cas de sphères superposées), pas de division ; supprimer « Plane Shift 10d6 » comme référence AoE ; retirer l'artefact d'édition « Misty Step? no — that's 2nd » ; résoudre la contradiction Scorching Ray (un sort de 2e à 6d6 réparti sur 3 attaques est légitime — reformuler l'anti-pattern en « single-target, single-roll 6d6 at 2nd level »).

- [ ] **Step 2 : « 12 classes »** — corriger « all 13 standard PHB 2024 classes » : le PHB 2024 a 12 classes, 8 avec listes de sorts (Bard, Cleric, Druid, Paladin, Ranger, Sorcerer, Warlock, Wizard) ; l'Artificier est hors PHB (mise à jour postérieure).

- [ ] **Step 3 : Étiquette de scaling unifiée** — partout « Using a Higher-Level Spell Slot » (2024), supprimer « At Higher Levels » (2014).

- [ ] **Step 4 : Ajouter la table de soins par niveau** — nouveau tableau dans `spell-levels-and-tiers-2024.md` : Cure Wounds 2d8+mod (1er, contact), Healing Word 2d4+mod (1er, Bonus Action, 60 ft — le premium Bonus Action+distance se paie en dés), Mass Healing Word 2d4+mod (3e, 6 cibles), Mass Cure Wounds 5d8+mod (5e, 6 cibles), Heal 70 PV (6e), avec la règle de design : « healing scales roughly half as fast as damage; bonus-action healing pays a die-size premium ».

- [ ] **Step 5 : Vérifier + commit**

```bash
git add plugins/ttrpg-creation/skills/spell-creator/
git commit -m "fix(ttrpg-creation): spell benchmarks verified against PHB 2024; healing benchmark table added"
```

### Task 7: backgrounds — vraie structure PHB 2024

**Files:**
- Modify: `plugins/ttrpg-creation/skills/backgrounds/SKILL.md` (structure de sortie, phases, checklist, benchmarks de feats)

- [ ] **Step 1 : Remplacer la structure de sortie** — un background 2024 = description ; **Ability Scores** (trois caractéristiques désignées, format « Ability Scores: Intelligence, Wisdom, Charisma ») ; **Feat** (un Origin feat) ; **Skill Proficiencies** (deux compétences **fixes**, pas de liste au choix) ; **Tool Proficiency** (une) ; **Equipment** (« Choose A or B: (A) [package] ; (B) 50 GP »). Supprimer « Background Feature » et « Suggested Characteristics » de la structure obligatoire et de la checklist.

- [ ] **Step 2 : Option Legacy étiquetée** — nouvelle section optionnelle « Legacy 2014-style flavor (optional add-on) » : Feature narrative + tables traits/idéaux/liens/défauts, précédée de « these elements are NOT part of the 2024 structure; offer only on request, clearly labeled ».

- [ ] **Step 3 : Supprimer le guide de feat interne** — retirer les lignes de design de feat maison ; renvoi dur : « custom Origin feat design → `feat-creator` (single authority) ». Corriger la description d'Alert : version 2024 = Initiative Proficiency + échange d'initiative avec un allié consentant (plus de « can't be surprised »).

- [ ] **Step 4 : Retirer le prompt Midjourney obligatoire** — le sortir de la checklist ; une ligne optionnelle « illustration prompt on request → `midjourney-prompt-generator` ».

- [ ] **Step 5 : Vérifier + commit** — Grep : `Background Feature|Suggested Characteristics` uniquement dans la section Legacy.

```bash
git add plugins/ttrpg-creation/skills/backgrounds/
git commit -m "fix(ttrpg-creation): backgrounds emit the real PHB 2024 structure; 2014 elements become labeled Legacy option"
```

### Task 8: npc-creator — gabarits 2024, CR délégué

**Files:**
- Modify: `plugins/ttrpg-creation/skills/npc-creator/references/stat-block-templates.md`
- Modify: `plugins/ttrpg-creation/skills/npc-creator/SKILL.md` (seuils de tiers)

- [ ] **Step 1 : Convertir les trois gabarits au layout MM 2024** — même format que Task 3 Step 1 (Initiative, MOD/SAVE intégrés, Immunities fusionnées, « CR 1 (XP 200; PB +2) », « *Melee Attack Roll:* +3 »). Alignement au format 2024 (après le type, plus de parenthèse d'espèce systématique).

- [ ] **Step 2 : Supprimer les formules de CR inventées** — retirer « Offensive CR = (DPR × 3) ÷ 2 » et « Defensive CR = HP ÷ Expected Damage per Level » ; remplacer par : « for CR math, follow `monster-creator`'s cr-design-protocol; validate any table-facing stat block with `stat-block-validator` ».

- [ ] **Step 3 : Clarifier la bascule de tiers** — Tier 2 = CR 1/2–5 ; Tier 3 = CR 6+ **ou** tout PNJ prévu comme rencontre-clé ; « Legendary actions » réservées aux PNJ prévus en combat de boss solo (pas un seuil de CR).

- [ ] **Step 4 : Vérifier + commit** — Grep : `Melee Weapon Attack|Offensive CR` → 0 occurrence.

```bash
git add plugins/ttrpg-creation/skills/npc-creator/
git commit -m "fix(ttrpg-creation): npc-creator templates in MM 2024 syntax; CR math delegated to monster-creator/validator"
```

### Task 9: stat-block-validator — valider le vrai format 2024

**Files:**
- Modify: `plugins/ttrpg-editorial/skills/stat-block-validator/SKILL.md`
- Modify: `plugins/ttrpg-editorial/skills/stat-block-validator/references/` (fichier de format + cr-math)

- [ ] **Step 1 : Corriger le check 1 (format)** — le canon devient le layout MM 2024 de Task 3 Step 1 : exiger la ligne **Initiative**, les saves **intégrés** au tableau (flagger une ligne « Saving Throws » séparée comme du 2014), la ligne **Immunities fusionnée** (flagger « Condition Immunities » séparée), accepter la ligne **Gear**, supprimer le « PB +X » redondant du template (le PB vit dans la ligne CR).

- [ ] **Step 2 : Assumer la provenance du CR-math** — renommer l'en-tête de la table : « CR construction table (DMG 2014 method — still the best public approximation; published 2024 monsters deliberately deviate, especially at low CR where HP run far below these bands) ».

- [ ] **Step 3 : Corriger les trois incohérences arithmétiques** — (a) trancher « Final CR = round to nearest standard CR » (supprimer le `ceiling`) ; (b) corriger la formule HP dupliquée (comparer la formule déclarée **au HP affiché**) ; (c) convention d'arrondi : moyenne de dés arrondie à l'inférieur (38,5 → 38), dire « floor » et non « ceiling ».

- [ ] **Step 4 : Nomenclature de sévérité unique** — remplacer Major/Medium/Minor/Informational dans le corps par **Critical / High / Medium / Low / Info** (celle du frontmatter et du director — préfigure Task 13).

- [ ] **Step 5 : Auto-test + commit** — coller le stat block d'un monstre officiel du MM 2024 (transcrit à la main) en fixture dans une nouvelle section « Self-test » de la référence format : le validator doit le déclarer conforme. Vérifier à la lecture.

```bash
git add plugins/ttrpg-editorial/skills/stat-block-validator/
git commit -m "fix(ttrpg-editorial): validator now validates the real MM 2024 layout; CR-math provenance stated; unified severities"
```

### Task 10: Corrections factuelles ponctuelles (feat, converter, print)

**Files:**
- Modify: `plugins/ttrpg-creation/skills/feat-creator/references/feat-categories-2024.md`
- Modify: `plugins/ttrpg-editorial/skills/adventure-converter/SKILL.md` + `references/5e-2014-to-2024-deltas.md`
- Modify: `plugins/ttrpg-print/skills/ttrpg-print-design/SKILL.md`

- [ ] **Step 1 : feat-creator** — Boon of Fate : remplacer « d10 swing » par **2d4**.

- [ ] **Step 2 : adventure-converter** — Channel Divinity 2024 : **2 emplois au niveau 2, 3 au niveau 6, récupération d'un emploi par Short Rest** (tout par Long Rest) ; corriger le SKILL.md et la référence pour qu'ils disent la même chose. Ajouter dans la checklist de publication du chemin →2024 une case obligatoire : « every converted stat block passed `stat-block-validator` ».

- [ ] **Step 3 : ttrpg-print-design** — saddle-stitch : « page count must be divisible by **4** (each folded sheet = 4 pages); divisible-by-2 applies to perfect binding only » ; couverture d'encre : « POD (DriveThruRPG/Lightning Source): keep total ink coverage ≤ ~240%; the 300%/280% figures are traditional offset values ».

- [ ] **Step 4 : Vérifier + commit**

```bash
git add plugins/ttrpg-creation/skills/feat-creator/ plugins/ttrpg-editorial/skills/adventure-converter/ plugins/ttrpg-print/skills/ttrpg-print-design/
git commit -m "fix: point factual corrections (Boon of Fate 2d4, Channel Divinity 2024, saddle-stitch /4, POD ink limits)"
```

### Task 11: Fusion ttrpg-tables — exécuter ce qui était annoncé

**Files:**
- Move: `plugins/ttrpg-tables/skills/random-encounter-creator/references/*` → `plugins/ttrpg-tables/skills/urban-d100-encounters/references/`
- Move: le script Python de random-encounter-creator → `plugins/ttrpg-tables/skills/urban-d100-encounters/scripts/generate_encounters.py`
- Modify: `plugins/ttrpg-tables/skills/random-encounter-creator/SKILL.md` (dépréciation)
- Modify: `plugins/ttrpg-tables/skills/urban-d100-encounters/SKILL.md` (§10, §13 : chemins réels ; taxonomie ; doctrine des noms)
- Modify: `plugins/ttrpg-tables/.claude-plugin/plugin.json` (description)

- [ ] **Step 1 : Rapatrier** — déplacer `variety-pools.md`, `encounter-templates.md` et le script sous `urban-d100-encounters/` ; corriger §13 (file placement) pour refléter l'arborescence réelle.

- [ ] **Step 2 : Déprécier `random-encounter-creator`** — réécrire sa description frontmatter : « DEPRECATED — superseded by urban-d100-encounters (same plugin), kept one MINOR release for compatibility. Do not trigger for new work; route to urban-d100-encounters. » ; vider le corps au profit d'un renvoi. (Suppression physique au prochain MAJOR — noter au CHANGELOG.)

- [ ] **Step 3 : Réconcilier les doctrines** — dans `encounter-templates.md` rapatrié : supprimer « Never use proper nouns » et aligner sur le format sept champs (PNJ nommés) ; mapper les 6 types de l'ancien skill sur les 11 thèmes du nouveau (table de correspondance en tête de fichier).

- [ ] **Step 4 : Corriger le script** — dans `generate_encounters.py` : paramètre `--model` **obligatoire** (supprimer le défaut daté) ; `max_tokens=16000` ou batchs de 10 ; matching du VarietyTracker par mots entiers (`re.search(r'\b'+re.escape(w)+r'\b', …)`) ; câbler `targets` réellement dans `_calculate_batch_specs` (les ratios de batch dérivent des cibles restantes, plus des ratios fixes) ; injecter `focus_district` dans le prompt. Vérifier : `python -m py_compile`.

- [ ] **Step 5 : Vérifier + commit** — `validate.py` passe (le skill déprécié reste déclaré) ; Grep dans urban-d100 : plus de référence à des chemins de l'ancien dossier.

```bash
git add plugins/ttrpg-tables/
git commit -m "feat(ttrpg-tables): execute the announced fusion - deprecate random-encounter-creator, repatriate script+references"
```

### Task 12: Release P0

**Files:**
- Modify: `CHANGELOG.md`, `.claude-plugin/marketplace.json`, `plugins/*/​.claude-plugin/plugin.json`, `README.md`

- [ ] **Step 1 : Bumps** — `ttrpg-creation` 1.4.0 → 1.5.0 (MINOR : refontes de références), `ttrpg-editorial` → MINOR (références écrites + validator corrigé), `ttrpg-tables` → **2.0.0** (MAJOR : dépréciation d'un skill), `ttrpg-print` → PATCH ; marketplace.json aligné.

- [ ] **Step 2 : Entrée CHANGELOG** — une entrée « P0 — remédiation revue designer » listant par plugin : corrections factuelles 2024 (avec les valeurs), références fantômes écrites, fusion tables exécutée. Style maison : documenter le *pourquoi* (renvoyer à `docs/revue-designer-2026-08-07.md`).

- [ ] **Step 3 : Vérifier + commit**

```bash
python scripts/validate.py
git add -A && git commit -m "chore: release P0 - remediation revue designer (fact-check 2024, phantom refs, tables fusion)"
```

---

## Phase P1 — Fiabiliser les contrats

### Task 13: Contrat de sortie éditorial normalisé

**Files:**
- Create: `plugins/ttrpg-editorial/references/output-contract.md` (niveau plugin, hors skills/)
- Modify: les 8 SKILL.md de ttrpg-editorial + `agents/ttrpg-publication-director.md`

**Interfaces:**
- Produces: sévérités **Critical / High / Medium / Low / Info** ; verdicts de skill **Ready / Ready with Caveats / Conditional / Major Revision** ; métrique `cliche_density` (n clichés ÷ n éléments audités, en %). Tous les skills éditoriaux et le director consomment ce vocabulaire.

- [ ] **Step 1 : Écrire `output-contract.md`** — définitions d'une ligne par niveau de sévérité (Critical = bloque la publication ; High = corriger avant launch ; Medium = corriger si temps ; Low = optionnel ; Info = contexte), mapping verdict-de-skill → verdict de launch du director (Ready→Launch-Ready, Ready with Caveats→Launch-Ready with Caveats, Conditional→Conditional, Major Revision→Major Revision Required), et les métriques chiffrées attendues par skill (cliché density ; DC clustering **seuil unique : >50 %** ; counts par sévérité).

- [ ] **Step 2 : Mettre chaque skill en conformité** — pour chacun des 8 : une ligne dans « Output » renvoyant au contrat + adapter sa nomenclature (le playtest passe de critical/high/… à la casse du contrat ; le reviewer garde ses 4 verdicts renommés Ready/Ready with Caveats/Conditional/Major Revision ; `ttrpg-cliche-buster` ajoute le bloc de sortie quantifié `cliche_density` + sévérité par cliché ; tic-auditor et reviewer alignent le seuil DC sur 50 %).

- [ ] **Step 3 : Réécrire les decision criteria du director** — chaque stage cite désormais exactement les sorties du contrat (plus de « blocking findings » ni « Publish/Reject » orphelins).

- [ ] **Step 4 : Vérifier + commit** — Grep transversal : `Major/|Publish / Conditional|Not Yet` → 0 occurrence hors CHANGELOG.

```bash
git add plugins/ttrpg-editorial/
git commit -m "feat(ttrpg-editorial): normalized output contract (severities, verdicts, metrics) across 8 skills + director"
```

### Task 14: Handoff scenario-architect → scenario-writer

**Files:**
- Modify: `plugins/ttrpg-creation/skills/scenario-writer/SKILL.md` (nouvelle section Intake + gabarits)
- Modify: `plugins/ttrpg-creation/agents/scenario-architect.md` (Stage 2, renvoi mort, fusion 4+7)

- [ ] **Step 1 : Section « Consuming a Scenario Design Brief »** dans scenario-writer — mapping section par section : technical card → paramètres du Step 1 ; premise/antagonist/stakes & clock → Dynamic Timeline ; structure pattern → choix du gabarit (Step 2) ; key NPCs → flash method (existants, ne pas re-créer) ; encounter shortlist → scènes load-bearing. Règle dure : « never silently re-decide a locked tradeoff; surface conflicts back to the user ».

- [ ] **Step 2 : Deux gabarits structurels non-nodaux** — ajouter à l'architecture du scénario : **Heist** (phases Casing → Plan → Execution avec complication obligatoire → Escape ; les joueurs planifient, le MJ ne pré-écrit que les obstacles) et **Time-pressure** (timeline serrée + 3 clocks visibles ; chaque scène coûte du temps affiché). Chacun : schéma de scènes, où placer les trois indices, conditions de fin.

- [ ] **Step 3 : scenario-architect** — Stage 2 : ajouter 2 questions lignes/voiles + contenu mature (report dans le brief, champ « Content boundaries ») ; fusionner Stage 4 et Stage 7 (set pieces = germes de la shortlist ; le stage final devient validation + résolutions alternatives) ; remplacer le renvoi « campaign-architect » par « out of scope — one scenario at a time; campaign arcs are the user's own material ».

- [ ] **Step 4 : Vérifier + commit** — Grep : `campaign-architect` → 0.

```bash
git add plugins/ttrpg-creation/
git commit -m "feat(ttrpg-creation): scenario-writer consumes the Design Brief; heist/time-pressure templates; architect asks content boundaries"
```

### Task 15: Baseline 5e 2024 partagée

**Files:**
- Create: `plugins/ttrpg-creation/references/5e-2024-baseline.md`
- Modify: les 4 bibliothèques d'effets (`trait-and-action-library.md`, `property-library.md`, `spell-effect-library.md`, `feat-effect-library.md`) + `encounter-builder` et `dungeon-creator` (renvois)

- [ ] **Step 1 : Écrire la baseline** — sections : conditions officielles 2024 (liste + une ligne d'effet chacune) ; types de dégâts ; patterns de recharge (Recharge 5–6, X/Day, rest-based) avec **une seule** définition ; table CR → XP → PB unique ; layout de stat block MM 2024 (celui de Task 3) ; **deltas 2024** : surprise = la créature surprise a le **Désavantage à son jet d'initiative** (plus de surprise round), potion = Bonus Action, lair actions/regional effects supprimés du MM 2024, Immunities fusionnées, budgets de rencontre additifs sans multiplicateur, 3 attitudes sociales + action Influence.

- [ ] **Step 2 : Brancher les renvois** — chaque bibliothèque d'effets ouvre sur « shared definitions (conditions, damage types, recharge, CR/XP table): see `../../references/5e-2024-baseline.md` — do not redefine » et supprime ses redéfinitions locales de recharge/conditions.

- [ ] **Step 3 : Vérifier + commit** — Grep : une seule définition de « Recharge 5–6 » dans le plugin.

```bash
git add plugins/ttrpg-creation/
git commit -m "feat(ttrpg-creation): shared 5e-2024-baseline reference; effect libraries stop redefining shared mechanics"
```

### Task 16: encounter-builder — trancher les maths

**Files:**
- Modify: `plugins/ttrpg-creation/skills/encounter-builder/SKILL.md`
- Modify: `references/xp-budget-and-difficulty-2024.md`, `references/social-and-exploration-protocols.md`, `references/chase-and-downtime-protocols.md`

- [ ] **Step 1 : Supprimer le double comptage** — les budgets 2024 sont **additifs** : retirer le multiplicateur ×1,25–×2,5 de la feuille de calcul (§7) ; le remplacer par une note qualitative : « 8+ creatures: action economy alone raises real difficulty — prefer fewer, stronger monsters or add terrain ». Corriger la « honest note » (la table est 2024, pas 2014).

- [ ] **Step 2 : Budget journalier** — supprimer la table 2014 « preserved in 2024 » ; la remplacer par une guidance maison assumée : « 2024 dropped the daily XP budget; rule of thumb: 2 Moderate + 1 High encounters between long rests at most tiers, adjust by attrition observed ».

- [ ] **Step 3 : Ré-étiqueter les frameworks maison** — échelle sociale : « the 2024 rules define three attitudes (Friendly / Indifferent / Hostile) and the Influence action; the 5-state ladder below is a house extension » ; protocole de chase : « house framework (the DMG chase rules work differently); labeled as such » ; élévation : supprimer « +5% (advantage per some interpretations) », dire « no RAW bonus; grant advantage only via cover/hidden logic ».

- [ ] **Step 4 : Surprise 2024 + objets magiques** — intégrer : embuscade = cible surprise a le Désavantage à l'initiative ; ajouter « a party with strong magic items plays ~1 level higher — budget accordingly (DMG 2024 guidance) ».

- [ ] **Step 5 : Vérifier + commit**

```bash
git add plugins/ttrpg-creation/skills/encounter-builder/
git commit -m "fix(ttrpg-creation): encounter budgets purely additive (2024), house frameworks labeled, surprise 2024 integrated"
```

### Task 17: Doctrine read-aloud unifiée

**Files:**
- Modify: `plugins/ttrpg-creation/skills/read-aloud-crafter/SKILL.md` + `references/tone-examples.md`, `references/transformation-workflow.md`
- Modify: `plugins/ttrpg-creation/skills/scenario-writer/SKILL.md` (norme read-aloud)

- [ ] **Step 1 : Trois formats nommés** — définir dans read-aloud-crafter : **Flash** (1–2 phrases, transition/re-visite), **Standard** (1–2 paragraphes, l'entrée de scène par défaut), **Set-piece** (3–4 paragraphes max, révélations majeures — Literary compris). scenario-writer renvoie à ces formats : ses boxed texts sont des **Standard** ; « 3-5 lines » devient « Standard format (see read-aloud-crafter) ».

- [ ] **Step 2 : Règle de préservation des indices** — nouvelle étape du workflow : l'appelant fournit la liste des éléments load-bearing (indices, sorties, dangers visibles) ; vérification de sortie : chacun reste perceptible. Pont explicite avec la three-clue rule de scenario-writer.

- [ ] **Step 3 : Corriger les exemples fautifs** — réécrire l'exemple Erotica de `tone-examples.md` sans scripter les réactions corporelles du joueur (décrire le stimulus, jamais « your pulse quickens ») ; rendre la question d'engagement finale optionnelle avec 3 alternatives (silence, détail saillant, menace en mouvement) et une note anti-tic (« vary or omit; twelve "What do you do?" per scenario is a tic »).

- [ ] **Step 4 : Vérifier + commit** — Grep dans tone-examples : `[Yy]our pulse|heat bloom` → 0.

```bash
git add plugins/ttrpg-creation/skills/read-aloud-crafter/ plugins/ttrpg-creation/skills/scenario-writer/
git commit -m "feat(ttrpg-creation): unified read-aloud doctrine (Flash/Standard/Set-piece), clue-preservation rule"
```

### Task 18: Triangle Midjourney réconcilié

**Files:**
- Create: `plugins/ttrpg-print/references/filter-navigation.md` (référence partagée niveau plugin)
- Modify: `plugins/ttrpg-print/skills/midjourney-prompt-generator/SKILL.md`, `.../tarot-card-portrait/SKILL.md`, `.../midjourney-prompt-auditor/SKILL.md`

- [ ] **Step 1 : Extraire la navigation de filtres** — une seule référence partagée reprenant la meilleure version des trois doctrines ; les trois SKILL.md la pointent et suppriment leur copie locale.

- [ ] **Step 2 : Conformer les exemples aux 7 checks** — dans le générateur et le tarot : réécrire les exemples verbeux (« emanating quiet power and ancient wisdom ») en vocabulaire à fort signal, **un seul** flourish poétique par prompt en position finale ; règle de sortie : « run every deliverable prompt through `midjourney-prompt-auditor` (batch mode for card sets) before spending credits ».

- [ ] **Step 3 : Fraîcheur de version** — frontmatter `last-verified: 2025-04` sur les trois skills + instruction en tête : « ask the user's current MJ version before parameter advice; version defaults drift » ; dé-pinner `--v 7` codé en dur dans le tarot (paramètre à confirmer).

- [ ] **Step 4 : Pondérer l'auditeur** — checks 1, 2, 6 = Blocking ; 3, 5, 7 = Advisory ; 4 = Contextuel ; verdict global « generate / fix first / rewrite ». Sortir la checklist Fantasy Vixens vers un format « House Style Checklist » injectable (la FV part en exemple documenté, frontière fantasy-vixens-skills notée).

- [ ] **Step 5 : Vérifier + commit**

```bash
git add plugins/ttrpg-print/
git commit -m "feat(ttrpg-print): reconcile the Midjourney triangle - shared filter-navigation, auditor-compliant examples, weighted checks"
```

### Task 19: Stage Conformité (licences, IA, sécurité, accessibilité)

**Files:**
- Create: `plugins/ttrpg-editorial/references/compliance-checklist.md`
- Modify: `plugins/ttrpg-editorial/skills/ttrpg-supplement-reviewer/SKILL.md` (axe 7)
- Modify: `plugins/ttrpg-editorial/agents/ttrpg-publication-director.md` (Stage 5b)
- Modify: `plugins/ttrpg-editorial/skills/digital-product-evaluator/SKILL.md` (déclaration IA)

- [ ] **Step 1 : Écrire `compliance-checklist.md`** — quatre blocs : **Licence** (5e : SRD 5.1 CC-BY vs SRD 5.2, interdits de marque ; PF2e : ORC + politique Paizo ; OSR/Shadowdark : licence tierce), **Déclaration IA** (DTRPG exige la case « Created with AI » — non-déclaration = risque de retrait de fiche), **Sécurité** (content warnings structurés, lines & veils du produit, safety tools cités pour le contenu mature), **Accessibilité** (PDF taggé/signets, contraste, alt-text de cartes). Chaque item : verdict bloquant/non-bloquant.

- [ ] **Step 2 : Axe 7 du reviewer + Stage 5b du director** — le reviewer gagne l'axe « Publication compliance » (charge la checklist) ; le director insère le Stage 5b entre revue éditoriale et conversion, skip rules : jamais skippé si intent commercial.

- [ ] **Step 3 : digital-product-evaluator** — sous-section bloquante de l'axe Listing : conformité de déclaration IA + mentions de licence sur la fiche ; réconcilier les chiffres PWYW (une seule fourchette : 30–50 % du prix suggéré, datée).

- [ ] **Step 4 : Vérifier + commit**

```bash
git add plugins/ttrpg-editorial/
git commit -m "feat(ttrpg-editorial): compliance stage (licensing, AI declaration, safety, accessibility) wired into reviewer, director, evaluator"
```

### Task 20: Playtest honnête

**Files:**
- Modify: `plugins/ttrpg-editorial/skills/ttrpg-playtest-orchestrator/SKILL.md`

- [ ] **Step 1 : Section « Limits of simulation »** — obligatoire dans chaque rapport : cinq personas issus du même modèle partagent les mêmes priors ; pas de variance réelle des dés ni de dynamique de table ; recommandation systématique d'un playtest humain avant publication ; interdiction de revendiquer « playtested » sur une fiche produit sur la seule foi de la simulation.

- [ ] **Step 2 : Persona « Chaos » (6e, optionnelle)** — décisions à faible probabilité, hors-piste délibéré, teste la solidité (que casse un joueur qui n'adhère pas au contrat implicite du scénario ?).

- [ ] **Step 3 : Mini-pass « GM usability »** — trois questions dans le pass 1 : temps de prep estimé, « info en 10 secondes » sur 3 sondages aléatoires, gestion des ratés (que fait le MJ quand un jet clé échoue ?).

- [ ] **Step 4 : Vérifier + commit** — sévérités déjà alignées par Task 13.

```bash
git add plugins/ttrpg-editorial/skills/ttrpg-playtest-orchestrator/
git commit -m "feat(ttrpg-editorial): playtest declares simulation limits; Chaos persona; GM usability mini-pass"
```

### Task 21: jdr-fr — protéger jeuxderole.org, franciser fanzine-advice

**Files:**
- Modify: `plugins/jdr-fr/skills/mots-rares-jdr/SKILL.md`
- Modify: `plugins/jdr-fr/skills/fanzine-advice/SKILL.md`

- [ ] **Step 1 : mots-rares — vérification bloquante** — nouvelle étape 2bis : « confirmer que le mot figure dans un dictionnaire de référence (CNRTL/TLFi ou Littré) ; si l'étymologie n'est pas certaine, la formuler prudemment ("probablement de…") et le signaler à l'utilisateur ; ne jamais publier une étymologie non sourcée comme un fait ».

- [ ] **Step 2 : mots-rares — bloc SEO** — métadonnées de sortie : slug, meta description (~155 caractères), title pattern, tags de genre (méd-fan/SF/horreur/contemporain) en plus de `rare, mots-rares`, et 2–3 liens internes suggérés avec l'instruction de demander la liste des articles existants du glossaire (dédup incluse).

- [ ] **Step 3 : fanzine-advice — francisation** — sortie en **français par défaut** (l'anglais sur demande), exemples réécrits en registre zine francophone (références : Casus Belli, fanzines FR), et règle d'authenticité en étape 0 : « demander 1–2 anecdotes de table réelles à l'utilisateur ; à défaut, marquer les scènes comme composites/illustratives — jamais de faux souvenir à la première personne présenté comme vécu ».

- [ ] **Step 4 : Vérifier + commit**

```bash
git add plugins/jdr-fr/
git commit -m "feat(jdr-fr): blocking etymology verification + SEO block for mots-rares; fanzine-advice francise + authenticity rule"
```

### Task 22: Release P1

**Files:**
- Modify: `CHANGELOG.md`, `.claude-plugin/marketplace.json`, `plugins/*/​.claude-plugin/plugin.json`, `README.md`

- [ ] **Step 1 : Bumps MINOR** — `ttrpg-creation`, `ttrpg-editorial`, `ttrpg-print`, `jdr-fr` ; marketplace aligné ; README : mention du contrat de sortie et du stage conformité.

- [ ] **Step 2 : Entrée CHANGELOG** « P1 — contrats et cohérence » (contrat de sortie, handoff architecte→writer, baseline partagée, conformité, playtest honnête).

- [ ] **Step 3 : Vérifier + commit**

```bash
python scripts/validate.py
git add -A && git commit -m "chore: release P1 - output contracts, shared baseline, compliance stage"
```

---

## Phase P2 — Outillage et durcissement

### Task 23: Scripts anti-tic réels

**Files:**
- Create: `plugins/ttrpg-tables/skills/urban-d100-encounters/scripts/check_injection.py`
- Create: `plugins/ttrpg-tables/skills/urban-d100-encounters/scripts/check_sensory_match.py`
- Create: `plugins/ttrpg-tables/skills/urban-d100-encounters/scripts/test_checks.py`
- Modify: `plugins/ttrpg-tables/skills/urban-d100-encounters/SKILL.md` (§7.7 : chemins réels)

- [ ] **Step 1 : Écrire le test d'abord** — `test_checks.py` (unittest, stdlib) : un fixture Markdown de 6 entrées dont deux phrases ◇ partagent 6 mots consécutifs (doit être flaggé), deux ◇ n'en partagent que 3 (ne doit pas l'être), une entrée dont le champ ◈ dit « docks » mais dont les sens évoquent une forge (doit être flaggé par le check sensoriel).

- [ ] **Step 2 : Vérifier que les tests échouent** — `python -m unittest plugins/.../test_checks.py` → erreurs d'import attendues.

- [ ] **Step 3 : Implémenter `check_injection.py`** — parse les entrées (lignes par symbole de champ), extrait les phrases ◇, compare toutes les paires par n-grammes de mots (fenêtre 6, insensible à la casse, ponctuation strippée) ; sortie : liste `entry A ↔ entry B: shared "…"` + exit code 1 si au moins une violation (limite dure P-x du SKILL : >5 mots partagés).

- [ ] **Step 4 : Implémenter `check_sensory_match.py`** — lexiques sensoriels par type de lieu (dict en tête de fichier : docks, market, temple, alley, tavern, forge… ~10 entrées, 8-12 mots chacun) ; pour chaque entrée : si le lieu ◈ est reconnu et qu'aucun mot du lexique n'apparaît dans les champs descriptifs, warning (exit 0 — advisory, contrairement au check d'injection).

- [ ] **Step 5 : Tests verts + branchement** — `unittest` passe ; corriger §7.7 du SKILL.md avec les vrais chemins d'invocation ; ajouter l'appel des deux checks à la fin de `generate_encounters.py`.

- [ ] **Step 6 : Commit**

```bash
git add plugins/ttrpg-tables/skills/urban-d100-encounters/
git commit -m "feat(ttrpg-tables): real anti-tic scripts (injection + sensory match) with unit tests, wired into generator"
```

### Task 24: validate.py enrichi

**Files:**
- Modify: `scripts/validate.py`
- Create: `scripts/test_validate.py`

- [ ] **Step 1 : Tests d'abord** — `test_validate.py` (unittest + tempdir) : un faux plugin avec (a) un SKILL.md citant `references/absent.md` → erreur attendue ; (b) un script `.py` avec une SyntaxError → erreur attendue ; (c) une description de 1600 caractères → **erreur** (plus un warning) ; (d) un SKILL.md citant un skill inexistant en backtick (`fake-skill-name`) → warning attendu.

- [ ] **Step 2 : Vérifier l'échec** — `python -m unittest scripts/test_validate.py` → les nouvelles fonctions n'existent pas.

- [ ] **Step 3 : Implémenter quatre checks** dans `validate.py` :

```python
def check_referenced_files(skill_dir, skill_md_text, errors):
    # tout motif references/<name>.md ou scripts/<name>.py cité dans le
    # SKILL.md doit exister sous skill_dir (sinon: erreur)

def check_scripts_compile(plugin_dir, errors):
    # py_compile.compile(path, doraise=True) sur chaque *.py du plugin

def check_description_length(desc, errors):
    # > 1536 caractères passe de warning à erreur (troncature silencieuse)

def check_cross_skill_refs(all_skill_names, skill_md_text, warnings):
    # tout `nom-en-backticks` ressemblant à un skill (regex [a-z0-9-]{6,})
    # absent du marketplace ET des skills connus -> warning
```

- [ ] **Step 4 : Tests verts** — `python -m unittest scripts/test_validate.py` puis `python scripts/validate.py` sur le repo réel : corriger toute nouvelle erreur légitime détectée (c'est le but).

- [ ] **Step 5 : Commit**

```bash
git add scripts/
git commit -m "feat(scripts): validate.py checks referenced files, script compilation, description length (error), cross-skill refs"
```

### Task 25: CI GitHub Actions

**Files:**
- Create: `.github/workflows/validate.yml`

- [ ] **Step 1 : Écrire le workflow**

```yaml
name: validate
on: [push, pull_request]
jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: { python-version: "3.12" }
      - run: python scripts/validate.py
      - run: python -m unittest discover -s scripts -p "test_*.py"
      - run: python -m unittest discover -s plugins -p "test_*.py"
```

- [ ] **Step 2 : Vérifier localement** — exécuter les trois commandes du workflow ; toutes passent.

- [ ] **Step 3 : Commit + push + vérifier le run Actions**

```bash
git add .github/
git commit -m "ci: validate marketplace structure and run script tests on push/PR"
```

### Task 26: Conventions deprecated + last-verified

**Files:**
- Modify: `CONTRIBUTING.md`
- Modify: `scripts/validate.py` (+ test dans `scripts/test_validate.py`)

- [ ] **Step 1 : Documenter dans CONTRIBUTING** — (a) dépréciation : frontmatter `status: deprecated` + description préfixée « DEPRECATED — » + corps réduit au renvoi + retrait physique au prochain MAJOR ; (b) fraîcheur : frontmatter `last-verified: YYYY-MM` **obligatoire** pour tout skill adossé à une plateforme mouvante (Midjourney, DriveThruRPG), à rafraîchir à chaque vérification réelle.

- [ ] **Step 2 : Warning validate.py** — test puis implémentation : si `last-verified` présent et plus vieux que 6 mois par rapport à la date du jour → warning « stale platform knowledge ».

- [ ] **Step 3 : Appliquer** — poser `last-verified: 2025-04` sur les 3 skills Midjourney (déjà fait en Task 18 — vérifier) et `2026-01` sur digital-product-evaluator ; `status: deprecated` sur random-encounter-creator (cohérent avec Task 11).

- [ ] **Step 4 : Vérifier + commit**

```bash
git add CONTRIBUTING.md scripts/ plugins/
git commit -m "feat: deprecation and last-verified conventions, enforced by validate.py warnings"
```

### Task 27: Galerie d'exemples + purge des derniers pointeurs

**Files:**
- Modify: `examples/TEMPLATE.md`, `examples/README.md`, `examples/feat-creator-dons-zarathar.md`
- Modify: `plugins/ttrpg-creation/skills/settlement-toolkit-creator/SKILL.md`
- Modify: `plugins/ttrpg-editorial/skills/name-revision/SKILL.md` (+ sa liste de noms)

- [ ] **Step 1 : Version du plugin dans le frontmatter d'exemple** — TEMPLATE.md gagne `plugin-version:` ; README.md documente son rôle de baseline de régression ; l'exemple Zarathar existant est estampillé `plugin-version: 1.4.0`.

- [ ] **Step 2 : Purger les pointeurs morts restants** — settlement-toolkit : remplacer le renvoi « general TTRPG skill » par les intégrations réelles (`faction-creator` pour les tensions locales, `npc-creator` pour les 3 PNJ majeurs, `read-aloud-crafter` pour les descriptions, `urban-d100-encounters` pour les tables promises).

- [ ] **Step 3 : Résoudre le conflit Maren** — dans name-revision : passer la liste binaire en trois niveaux (interdit / à justifier / fréquence surveillée) ; retirer « Maren » du niveau interdit avec la note « published house canon (see brand-profiles.md) — never flag published names » ; dédoublonner Lysander ; retirer Nolwenn de la contradiction suffixe (ou l'exception est documentée).

- [ ] **Step 4 : Vérifier + commit**

```bash
git add examples/ plugins/
git commit -m "chore: example baseline versioning, dead pointers purged, name-revision tiers resolve the Maren conflict"
```

### Task 28: Release P2

**Files:**
- Modify: `CHANGELOG.md`, `.claude-plugin/marketplace.json`, `plugins/*/​.claude-plugin/plugin.json`

- [ ] **Step 1 : Bumps** — `ttrpg-tables` MINOR (scripts), `ttrpg-editorial` PATCH (name-revision), marketplace MINOR ; entrée CHANGELOG « P2 — outillage » (scripts anti-tic, validate enrichi, CI, conventions deprecated/last-verified).

- [ ] **Step 2 : Validation finale complète**

```bash
python scripts/validate.py
python -m unittest discover -s scripts -p "test_*.py"
python -m unittest discover -s plugins -p "test_*.py"
```

- [ ] **Step 3 : Commit final**

```bash
git add -A && git commit -m "chore: release P2 - tooling hardening (anti-tic scripts, enriched validation, CI, conventions)"
```

---

## Self-review (fait à la rédaction)

- **Couverture spec** : les 21 cases P0/P1/P2 du rapport de revue sont couvertes — P0-1→T1/T2, P0-2→T4/T5/T6/T10, P0-3→T9, P0-4→T7, P0-5→T11, P0-6→T10 ; P1-1→T13, P1-2→T14, P1-3→T15, P1-4→T17, P1-5→T18, P1-6→T19, P1-7→T20, P1-8→T16, P1-9→T21 ; P2-1→T24/T25, P2-2→T23, P2-3→T26, P2-4→T26, P2-5→T27, P2-6→T27 (+T14 pour campaign-architect). Le npc-creator (T8) et les corrections monster-creator (T3) relèvent du fact-check P0-2 élargi.
- **Types/nommage** : la nomenclature de sévérité introduite en T9 (Critical/High/Medium/Low/Info) est celle formalisée en T13 ; le layout MM 2024 défini en T3 est réutilisé tel quel en T8, T9 et T15 ; les chemins déplacés en T11 sont ceux consommés par T23.
- **Ordre** : T13 dépend de T1/T2 (références existantes) ; T15 dépend de T3 (layout) ; T23 dépend de T11 (emplacement des scripts) ; T26 dépend de T11 et T18. Les phases sont séquentielles, les tâches d'une phase peuvent se paralléliser sauf dépendances citées.
