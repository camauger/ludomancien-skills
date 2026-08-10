# Revue de designer JDR — marketplace ludomancien-skills

**Date** : 2026-08-07 · **Périmètre** : 28 skills + 3 agents + infrastructure (v1.4.0) · **Méthode** : lecture intégrale des SKILL.md, des dossiers `references/`, des agents, des scripts et de l'infrastructure, par quatre passes de revue parallèles (création narrative, mécaniques 5e, éditorial, tables/print/infra), puis synthèse croisée.

---

## Verdict d'ensemble

Le marketplace est **structurellement au-dessus des standards du genre** : workflows homogènes en six étapes, frontières inter-skills déclarées, progressive disclosure via `references/`, CHANGELOG qui documente le *pourquoi* des décisions, boucle galerie → références déjà éprouvée une fois (dons Zarathar → feat-creator v1.4.0). Trois agents aux patterns réellement distincts (orchestrateur d'audit, design partner, orchestrateur de génération). C'est un vrai système de production, pas une collection de prompts.

Mais la revue révèle **trois maladies systémiques** qui minent la promesse centrale (« publication-ready, 2024 rules ») :

1. **La conformité 2024 est inégale et parfois factice.** `feat-creator` est du vrai 2024 vérifié ; `encounter-builder` est du 2024 avec régressions ; `monster-creator`, `npc-creator`, `backgrounds` et — ironie maximale — `stat-block-validator` sont du 2014 remaquillé. Le validateur de conformité 2024 recalerait un vrai stat block du MM 2024.
2. **Des promesses documentaires non tenues** : quatre fichiers `references/` chargés par les skills éditoriaux **n'existent pas**, deux scripts Python de QA promis n'existent pas, la fusion des deux skills de tables d100 est annoncée en pied de page mais n'a jamais eu lieu.
3. **Pas de contrat de sortie commun** : le `ttrpg-publication-director` attend des métriques et des nomenclatures de sévérité que 4 de ses 7 stages ne produisent pas ; `scenario-architect` produit un brief que `scenario-writer` ne sait pas consommer.

Rien de tout cela n'est fatal — l'ossature est saine, les corrections sont localisées et le niveau d'exactitude visé est atteignable (feat-creator le prouve). Mais tant que ces trois chantiers ne sont pas faits, chaque output « publication-ready » exige une vérification manuelle que les skills prétendent justement épargner.

---

## Ce qui est réellement bon (à préserver et propager)

- **urban-d100-encounters §7.6 (règles anti-tic P1–P7)** — la meilleure section du repo : des modes de défaillance LLM réels, quantifiés, issus de six cycles éditoriaux. Personne d'autre ne documente ça.
- **feat-creator** — le standard de rigueur du marketplace : anatomie 2024 exacte, monnaie de calibrage falsifiable (« +1 ASI ≈ ½ feat »), verdict d'une ligne obligatoire, audit de stacking sur les sets.
- **editorial-tic-auditor** — taxonomie S/P/V/D/M/A/R/F/O/G remarquable ; l'insistance que les tics fréquentiels exigent un comptage (pas une lecture) est une observation rare et juste.
- **ttrpg-supplement-reviewer, axe Table Utility** — « scène jouable » définie opérationnellement, « info trouvable en 10 secondes », le « DC 15 problem » comme signature IA.
- **ttrpg-playtest-orchestrator, persona-coverage map** — « un scénario qui perd un archétype perd 20 % de la table » : artefact d'audit réellement innovant.
- **midjourney-prompt-auditor** — 7 checks opérationnels PASS/FAIL, distinction « tension productive vs conflit » de niveau expert.
- **dungeon-creator, triade disable/bypass/suffer** + télégraphie inversement proportionnelle à la létalité — du design de pièges moderne.
- **scenario-writer, cœur théorique** — three-clue rule, structure nodale, Dynamic Timeline : la synthèse Alexandrian appliquée proprement.
- **digital-product-evaluator** — le seul skill qui *date* ses chiffres périssables (« early 2026, verify in dashboard ») : cette pratique devrait être une convention du repo.
- **bestiary-builder** — framework de cohérence avant génération, roster pré-validé, audits par batch : l'architecture orchestrale de référence.
- **Le CHANGELOG lui-même** — mémoire de design, pas un log. La section « Trois agents, trois patterns distincts » est de la gouvernance de produit.

---

## Les sept maladies transversales

### 1. Références fantômes et promesses vides *(gravité : bloquant)*

- `ttrpg-supplement-reviewer` charge `system-mechanics.md`, `brand-profiles.md`, `stat-block-validation.md` — **aucun n'existe** (le dossier `references/` du skill n'existe même pas). L'axe Brand Alignment repose sur du vide.
- `editorial-tic-auditor` exige un cross-check contre `references/tic-library.md` — **inexistant**.
- `urban-d100-encounters` prescrit `check_injection.py` et `check_sensory_match.py` — **inexistants** ; et affirme que `generate_encounters.py` exécute le scan anti-tic — le script réel (dans le dossier de *l'autre* skill) ne le fait pas.
- Pointeurs morts : `settlement-toolkit-creator` renvoie à une « general TTRPG skill » inexistante ; `scenario-architect` redirige vers un `campaign-architect` qui n'existe pas.

Le modèle improvisera silencieusement à chaque trou — exactement le comportement que ces skills prétendent éradiquer.

### 2. Conformité 2024 factice *(gravité : bloquant pour la promesse commerciale)*

Erreurs factuelles vérifiables, par skill :

| Skill | Erreur | Réalité |
|---|---|---|
| `stat-block-validator` | Exige « Saves » séparés, « Condition Immunities » séparées, pas de ligne Initiative ni Gear | Le MM 2024 intègre les saves au tableau (MOD/SAVE), fusionne « Immunities », ajoute Initiative et Gear |
| `stat-block-validator` | Table CR étiquetée « 2024 » | C'est la table de construction du DMG **2014** relabellisée |
| `monster-creator` | Template 2014 ; lair actions + effets régionaux « obligatoires CR 5+ » présentés comme 2024 | Le MM 2024 a supprimé lair actions et effets régionaux |
| `monster-creator` | Exemples de CR massivement faux dans `combat-roles.md` (Roper « CR 15 » — réel : 5 ; Ogre « CR 1 » — réel : 2 ; etc.) | Document de calibration : dérive d'un à huit crans |
| `monster-creator` | Table HP = table DMG (CR 1 = 71–85 PV) | Les monstres CR 1 publiés tournent à 15–35 PV : les outputs seront des éponges molles |
| `magic-item-creator` | Armure +1 = Uncommon, +2 = Rare, +3 = Very Rare | Officiel : Rare / Very Rare / **Legendary** — sur-récompense d'un tier entier |
| `magic-item-creator` | Système de slots corporels + « max 2 rings » | Aucune règle de slots en 5e (c'est du 3.5/PF) |
| `magic-item-creator` | « Eight standard categories »… qui en liste neuf | Le DMG en compte neuf |
| `spell-creator` | Magic Missile « 4d6 piercing », Meteor Swarm « 40d6 split », « 13 classes PHB 2024 » | 3×(1d4+1) force ; 20d6+20d6 par créature ; 12 classes |
| `feat-creator` | Boon of Fate « d10 » | 2d4 (seule erreur trouvée — le standard de référence) |
| `encounter-builder` | Budgets 2024 **plus** multiplicateur de groupe ×1,25–×2,5 | Double comptage : les budgets 2024 sont additifs précisément parce qu'ils remplacent le multiplicateur — les combats sortiront un cran sous la difficulté annoncée |
| `encounter-builder` | Budget journalier « preserved in 2024 » | Table 2014, abandonnée en 2024 ; échelle sociale à 5 états attribuée au DMG 2024 (3 états réels) |
| `backgrounds` | Impose Background Feature + tables traits/idéaux/liens/défauts comme « structure 2024 exacte » | Structure **2014**, supprimée en 2024 (le 2024 : 3 caractéristiques, Origin feat, 2 compétences fixes, outil, équipement/50 po) |
| `npc-creator` | Gabarits 2014 (« Melee Weapon Attack », alignement 2014) + formules de CR inventées | Échoueraient au propre `stat-block-validator` du marketplace |
| `adventure-converter` | Channel Divinity : deltas contradictoires entre SKILL et référence, aucun conforme 2024 | 2 emplois niv. 2, 3 au niv. 6, +1/repos court |
| `ttrpg-print-design` | Saddle-stitch « divisible par 2 » | Divisible par **4** (une feuille pliée = 4 pages) — erreur qui coûte un refus d'imprimeur |

**Aussi** : la surprise 2024 (avantage à l'initiative, plus de surprise round) n'apparaît nulle part ; la potion en Bonus Action (2024) non plus — deux changements qui affectent directement encounter-builder, dungeon-creator et magic-item-creator.

### 3. Contrats d'interface rompus entre orchestrateurs et skills *(gravité : élevée)*

- `ttrpg-publication-director` : ses critères de décision citent « cliché density % » (que `ttrpg-cliche-buster` ne produit pas), « Critical/High » (le validator émet Major/Medium/Minor), « blocking findings » (le playtest émet critical/high/…), « Publish/Conditional/… » (le reviewer émet Ready/Almost/Not Yet/Rethink). **4 stages sur 7 orchestrent des sorties mal nommées ou inexistantes.**
- `scenario-architect` → `scenario-writer` : le brief est spécifié côté architecte, jamais consommé côté writer (aucun intake documenté). Pire : l'architecte propose 8 patterns structurels, le writer n'en sait construire qu'un (nodal). Un brief « heist » ou « siege » arrive chez un writer sans gabarit.
- Seuils contradictoires : DC clustering flaggé à >40 % (tic-auditor) vs >60 % (supplement-reviewer) — deux verdicts opposés possibles sur le même manuscrit dans le même pipeline.

### 4. La fusion ttrpg-tables jamais exécutée *(gravité : élevée)*

`urban-d100-encounters` porte en pied de page « *Fused from urban-d100-encounters + random-encounter-creator* » — mais `random-encounter-creator` existe toujours, avec des triggers en collision (« random encounter table » déclenche les deux), des taxonomies divergentes (11 thèmes vs 6 types) et une doctrine des noms propres contradictoire (« Never use proper nouns » vs PNJ nommés obligatoires). Le script et les meilleures références vivent dans le skill « zombie ». Rien de tout cela n'est tracé au CHANGELOG.

### 5. Doctrines internes contradictoires *(gravité : moyenne)*

- **Trois standards de read-aloud** : scenario-writer impose 3–5 *lignes* ; read-aloud-crafter fixe 3–4 *paragraphes* (Literary : 5) ; aucun n'arbitre.
- **Le triangle Midjourney** : le générateur et tarot-card-portrait produisent des prompts poétiques verbeux (« emanating quiet power and ancient wisdom ») que `midjourney-prompt-auditor` — même plugin — fait réécrire (vocabulaire low-signal, échec au Reduction Test). Trois doctrines de navigation de filtres dupliquées. Aucun des deux producteurs ne prescrit l'audit en QA.
- **Maren** : nom banni Tier 3 par `name-revision`… et utilisé comme exemple du catalogue maison par `ttrpg-supplement-reviewer`. Symptôme : aucune source de vérité du canon de marque.
- read-aloud-crafter viole ses propres règles (l'exemple Erotica scripte les réactions corporelles du joueur, pitfall explicitement proscrit trois pages plus loin).

### 6. Angle mort conformité, légal et sécurité *(gravité : élevée pour l'intent commercial)*

Aucun stage, aucun skill ne couvre : licences (SRD 5.1 CC-BY vs SRD 5.2, ORC pour PF2e, licence Shadowdark), **déclaration de contenu IA obligatoire sur DriveThruRPG** (risque de retrait de fiche — critique pour cette maison précisément), content warnings structurés et safety tools (attendus en 2026, d'autant plus avec un catalogue à registre mature), accessibilité (PDF taggés, contrastes). Le verdict « Launch-Ready » du director est optimiste au sens juridique du terme. Par ailleurs le playtest simulé ne se déclare jamais comme simulation — mentionner « playtested! » sur une fiche produit sur cette seule foi serait mensonger.

### 7. Le DPR comme monnaie unique + gravité Velnaris *(gravité : moyenne, de fond)*

- Monster, spell et item calibrent en dégâts ; le contrôle, la mobilité, le déni d'action et l'information sont des suppléments qualitatifs. Une monnaie secondaire partagée (« action ennemie déniée × probabilité d'échec au save ») rendrait les trois calibrages cohérents — feat-creator a déjà ouvert la voie avec sa monnaie « questions fermées par repos ».
- Le même exemplaire Velnaris (Cirelle, Morvaine, Maison des Vœux Rouges) traverse npc-creator, scenario-writer, faction-creator et read-aloud-crafter : pour des skills « setting-agnostic », tout output générique est tiré vers le noir-érotique urbain. Et les registres Sensuel/Suggestif de tarot-card-portrait + la checklist Fantasy Vixens de l'auditeur trouent la frontière « contenu adulte → fantasy-vixens-skills » que le README déclare.

---

## Revue condensée par plugin

### ttrpg-creation

| Skill | État | Le point clé |
|---|---|---|
| `feat-creator` | ★ Référence | Corriger Boon of Fate (2d4) ; ajouter courbe DPR du rider PB par palier |
| `scenario-writer` | Solide, 3 failles structurelles | Aucun budget de pacing (risque de scénario de 15 000 mots injouable en 4 h) ; ses propres exemples violent le fail-forward qu'il prêche ; pas d'intake du brief de l'architecte |
| `dungeon-creator` | Solide | DCs de pièges plats sous-calibrés en tier 3–4 ; pas de lien au budget journalier ; fonction « puzzle » sans bibliothèque |
| `encounter-builder` | Bon cœur, math à trancher | Double comptage budget 2024 × multiplicateur ; frameworks maison (chase, social 5 états) à ré-étiqueter comme tels |
| `monster-creator` | Refonte nécessaire | Table HP et exemples de CR faux, format 2014, lair actions présentées comme 2024 |
| `magic-item-creator` | Refonte des tables | Raretés d'armures décalées d'un tier, slots inventés, prix 2014 |
| `spell-creator` | Bon, benchmarks à vérifier | Dés de sorts nommés faux ; aucun benchmark de soins (manque le plus criant) |
| `npc-creator` | Bon design, stats fausses | Tiers + portrayal excellents ; stat blocks 2014 + formules CR inventées |
| `faction-creator` | Bon, statique | Manque un « tour de faction » (objectif + horloge + action par downtime) ; secrets des templates eux-mêmes clichés |
| `settlement-toolkit-creator` | Le plus maigre | Zéro références pour le livrable le plus long ; zéro intégration déclarée ; settlement statique |
| `backgrounds` | Erreur factuelle majeure | La structure produite est du 2014 (Feature + traits) vendue comme du 2024 |
| `read-aloud-crafter` | Bon, contradictoire | Trois standards de longueur en conflit ; « What do you do? » systématique = tic ; aucune règle de préservation des indices |
| `scenario-architect` (agent) | Excellent dialogue | Pas de question lignes/voiles au stage tonal (le bon endroit) ; stages 4 et 7 redondants ; renvoi vers agent inexistant |
| `bestiary-builder` (agent) | Excellente architecture | Budget tokens sous-estimé ×2–4 ; validator opt-in alors qu'il devrait être opt-out pour intent publication ; hérite des maths de monster-creator × N créatures |

### ttrpg-editorial

| Skill | État | Le point clé |
|---|---|---|
| `ttrpg-supplement-reviewer` | Meilleure grille, fondations vides | 3 références fantômes ; manque axe conformité (licence, warnings, accessibilité) |
| `editorial-tic-auditor` | Le plus sophistiqué | tic-library.md fantôme ; calibré pour anthologies érotiques, faux positifs garantis sur du vocabulaire mécanique JDR |
| `ttrpg-cliche-buster` | Mûr | Ne produit pas la « cliché density » que le director attend ; bibliothèque 100 % med-fan (rien horreur/urbain/romance) |
| `name-revision` | Utile, sur-bannit | Interdit Astrid/Edmund/Marcus (le problème est la fréquence, pas le nom) ; anglocentrique ; contradictions internes |
| `ttrpg-playtest-orchestrator` | Excellent concept | Ne dit jamais que c'est une *simulation* ; personas tous engagés et compétents (manquent le casual et le disruptif) |
| `digital-product-evaluator` | Le plus « métier » | Omission de la politique IA de DTRPG (le trou le plus grave) ; licences absentes ; itch.io survendu |
| `adventure-converter` | Cadrage exemplaire | Erreur Channel Divinity dans son propre exemple canonique ; licences des systèmes cibles absentes |
| `stat-block-validator` | Utile, promesse inversée | Son « format MM 2024 canonique » est du 2014 ; nomenclatures de sévérité incohérentes (frontmatter vs corps vs director) |
| `ttrpg-publication-director` (agent) | Bonne architecture | 4 stages sur 7 avec contrats d'interface rompus ; aucun stage conformité |

### ttrpg-tables · ttrpg-print · jdr-fr

| Skill | État | Le point clé |
|---|---|---|
| `urban-d100-encounters` | ★ (règles anti-tic) | Fusion à exécuter ; scripts QA fantômes ; aucune spec d'usabilité table (mise en page d100, budgets de mots, export VTT) |
| `random-encounter-creator` | Zombie | À déprécier/fusionner ; script daté (modèle codé en dur, `DistributionCalculator` = code mort, tracker qui matche « man » dans « woman ») |
| `ttrpg-print-design` | Bons fondamentaux | Saddle-stitch ÷4 ; specs encre génériques ≠ POD DTRPG ; angle mort majeur : le PDF *numérique* (signets, hyperliens, printer-friendly) — là où se font les ventes |
| `midjourney-prompt-generator` | Riche, figé | Pinné avril 2025 sans mécanisme de fraîcheur ; contredit son propre auditeur ; 983 lignes en monolithe |
| `midjourney-prompt-auditor` | ★ | Rendre les house styles pluggables ; pondérer la sévérité des 7 checks ; dater les connaissances de version |
| `tarot-card-portrait` | Dense | Le dernier kilomètre manque (bordure/typo en post-prod, format carte imprimée) ; arcanes mineurs absents ; scope adulte non documenté |
| `mots-rares-jdr` | Bien conçu | **Risque d'hallucination étymologique non traité** (vérification CNRTL/Littré à rendre bloquante) ; zéro SEO/maillage interne pour du contenu web |
| `fanzine-advice` | Bon contenu, mal rangé | Skill 100 % anglophone dans le plugin francophone ; anecdotes de table fabriquées sans règle d'authenticité |

### Infrastructure

- `validate.py` : propre mais purement structurel — ne vérifie ni l'existence des fichiers référencés (les références fantômes passent), ni la compilation des scripts, ni les collisions de triggers, ni la politique de langue. Le dépassement des 1536 caractères de description (troncature silencieuse de la découverte) n'est qu'un warning.
- Aucune CI (un workflow de 10 lignes rendrait la validation contractuelle).
- Aucun mécanisme de dépréciation (dont `random-encounter-creator` a besoin aujourd'hui).
- Galerie d'exemples : excellent mécanisme, couverture quasi nulle (1 exemple pour 28 skills) ; le frontmatter ne capture pas la version du plugin — impossible de s'en servir comme baseline de régression.
- Versioning : bon contrat, mais la refonte « v3.0 » d'urban-d100 est hors système et non tracée.

---

## Plan d'action priorisé

### P0 — Restaurer la crédibilité de la promesse (avant tout usage commercial)

- [ ] Écrire les 4 références fantômes (`brand-profiles.md`, `system-mechanics.md`, `tic-library.md`) ou supprimer les injonctions — et déléguer l'axe 2 du reviewer à `stat-block-validator`
- [ ] Passe de fact-checking règles 2024 sur toutes les tables de référence mécaniques (liste des erreurs en §2 ci-dessus — ce sont ces tables que le modèle citera mot pour mot dans chaque output)
- [ ] Corriger `stat-block-validator` contre un vrai stat block MM 2024 (Initiative, MOD/SAVE, Immunities fusionnées, Gear) et assumer la provenance DMG 2014 du CR-math
- [ ] Refondre `backgrounds` sur la vraie structure PHB 2024 (Feature et tables de traits → option « Legacy 2014 » étiquetée)
- [ ] Exécuter la fusion ttrpg-tables : déprécier `random-encounter-creator`, rapatrier script + références, unifier la taxonomie, tracer au CHANGELOG
- [ ] Corriger saddle-stitch (÷4) et les limites d'encre POD dans `ttrpg-print-design`

### P1 — Fiabiliser le système (contrats et cohérence)

- [ ] Définir un **contrat de sortie normalisé** (schéma commun de sévérité + verdicts) imposé aux 8 skills éditoriaux, et réécrire les decision criteria du director dessus — la correction au plus fort levier du repo
- [ ] Documenter l'intake du Scenario Design Brief côté `scenario-writer` + ajouter 2–3 gabarits structurels non-nodaux (heist, time-pressure) alignés sur les 8 patterns de l'architecte
- [ ] Créer `references/shared/5e-2024-baseline.md` : conditions, types de dégâts, patterns de recharge, table CR/XP unique, layout de stat block, deltas 2024 (surprise, potions, lair actions, Immunities) — source de vérité pour les 4 bibliothèques d'effets parallèles
- [ ] Unifier la doctrine read-aloud (formats nommés : Flash / Standard / Set-piece) entre scenario-writer et read-aloud-crafter
- [ ] Réconcilier le triangle Midjourney : exemples du générateur et de tarot conformes aux 7 checks, audit prescrit en QA systématique, une seule référence filter-navigation partagée, notes de péremption de version
- [ ] Ajouter un stage/axe **Conformité** au pipeline éditorial : licences (SRD 5.2/ORC/Shadowdark), déclaration IA DTRPG, content warnings + safety tools, accessibilité minimale
- [ ] Ajouter la clause « Limites de la simulation » au playtest-orchestrator + persona « Chaos » + mini-pass GM usability
- [ ] Trancher le double comptage XP d'encounter-builder (budgets additifs 2024 purs)
- [ ] Vérification étymologique bloquante (CNRTL/Littré) + bloc SEO dans `mots-rares-jdr` ; franciser ou reloger `fanzine-advice` + règle d'authenticité des anecdotes

### P2 — Outillage et durcissement

- [ ] CI GitHub Actions exécutant `validate.py` enrichi : existence des fichiers référencés dans les SKILL.md, `py_compile` des scripts, renvois inter-skills valides, collisions de triggers par similarité lexicale, langue par plugin, 1536 caractères en erreur
- [ ] Écrire les scripts anti-tic promis (`check_injection.py`, `check_sensory_match.py`) — une fois écrits, ils *sont* le premier eval automatisé du repo
- [ ] Statut `deprecated` (frontmatter + plugin.json) et convention de retrait
- [ ] Convention `last-verified: YYYY-MM` en frontmatter pour les skills adossés à des plateformes mouvantes (Midjourney, DTRPG) + warning de validate.py au-delà de N mois
- [ ] Version du plugin dans le frontmatter des exemples curés ; viser 1 exemple curé par skill (8 skills prioritaires : les tables, le tarot, monster, scenario)
- [ ] Purger les pointeurs morts (« general TTRPG skill », « campaign-architect ») ; retirer « Maren » de la liste bannie ou du canon maison

---

## Brainstorm — nouveaux skills, agents et outils

### Combler les trous du pipeline draft → launch

1. **`listing-writer`** *(ttrpg-editorial)* — le gap béant : `digital-product-evaluator` *juge* un listing que personne n'écrit. Génère blurb, tags, keywords, choix de catégorie, plan de preview PDF curé — puis s'auto-évalue via l'evaluator. Fermerait la boucle Stage 7 du director.
2. **`compliance-gate`** *(ttrpg-editorial)* — le stage manquant : licence par système cible (SRD 5.1/5.2, ORC, Shadowdark), déclaration IA DTRPG, content warnings structurés (lines & veils du produit), crédits d'art et polices, accessibilité minimale. Verdict bloquant/non-bloquant. Petit skill, gros risque couvert.
3. **`copyedit-fr`** *(jdr-fr ou ttrpg-editorial)* — personne ne traque coquilles, accords, orthotypographie française (espaces insécables, guillemets « », capitales accentuées) entre « manuscrit validé » et « PDF ». Complément naturel du tic-auditor (pattern vs ligne à ligne).
4. **`playtest-kit`** *(ttrpg-editorial)* — le pont simulation → réel : génère le kit de playtest humain (formulaire de feedback ciblé sur les findings du playtest simulé, protocole de session, grille de dépouillement). Rend honnête la mention « playtested ».
5. **`errata-manager`** *(ttrpg-editorial)* — post-launch : workflow de mise à jour de fichiers DTRPG, changelog produit, gestion des retours clients. L'evaluator a un mode post-launch ; rien ne gère la *suite*.

### Créer ce que les frontières excluent aujourd'hui

6. **`subclass-creator`** *(ttrpg-creation)* — l'exclusion la plus répétée du repo : « class features are out of scope » apparaît dans feat-creator, spell-creator, backgrounds… C'est la demande homebrew n°1 après les monstres. Le squelette éprouvé (workflow 6 étapes, calibration contre sous-classes officielles nommées, anti-patterns) est prêt à être répliqué.
7. **`species-creator`** *(ttrpg-creation)* — les espèces 2024 (plus d'ASI raciaux, traits repensés) sont un terrain de homebrew massif et mal calibré. Même moule.
8. **`trap-and-puzzle-creator`** *(ttrpg-creation)* — monster-creator avoue qu'aucun skill ne couvre les pièges… alors que dungeon-creator a une bibliothèque. Extraire, enrichir (bibliothèque de puzzles — la fonction de salle existe sans contenu), scaler par tier avec les bandes de sévérité DMG 2024.
9. **`wilderness-encounter-tables`** ou extension d'urban-d100 — les tables non-urbaines n'ont aucun équivalent (voyage, hex crawl, mer, Underdark). La machinerie anti-tic est réutilisable telle quelle.
10. **`treasure-budgeter`** *(ttrpg-creation)* — dungeon-creator promet des Treasure Summaries sans ancres chiffrées ; magic-item-creator a une cadence par tier jamais croisée. Un petit skill « budget de récompenses par niveau/site/campagne » relierait les deux.

### Agents et outillage de campagne

11. **`campaign-prep-agent`** — déjà pressenti dans le CHANGELOG (pattern « mémoire persistante », non exploré) : préparation hebdomadaire de session avec mémoire cross-sessions (état des factions, horloges, PNJ vivants/morts, fils ouverts). C'est aussi la réponse au constat « scenario-architect conçoit toujours ex nihilo alors que le cas réel du MJ est l'insertion dans un existant ».
12. **`campaign-bible`** *(équivalent JDR de series-continuity)* — source de vérité du canon : noms publiés (le problème Maren), lieux, factions, timeline. Modes BUILD/GUARD/AUDIT déjà éprouvés côté fiction ; le porter au canon de marque Ludomancien/Zarathar/Velnaris résoudrait la friction name-revision ↔ catalogue.
13. **`gm-screen-extractor`** — transforme n'importe quel produit fini (scénario, settlement, bestiaire) en aides de table condensées : fiche PNJ 6 lignes, cheat sheet de rencontre, écran une page. Répond au constat récurrent « le dossier complet n'est pas ce que le MJ a sous les yeux en session ».
14. **`vtt-exporter`** — export Foundry/structured JSON des tables d100, stat blocks et rencontres. Trivial techniquement, grosse valeur produit (les tables équiprobables en Markdown ne se tirent pas en VTT).
15. **`session-formats`** — adapter les outputs aux séances réelles de 2–3 h (le défaut 4–6 h de scenario-writer ignore la pratique dominante) : one-page dungeon, one-shot express, formats courts de fanzine (400 mots, listes, tables commentées).

### Infrastructure

16. **Harnais d'evals de skills** — le chaînon manquant : fixtures + verdicts attendus par skill (une d20 passée au scan anti-tic, un jeu de prompts MJ avec verdicts de l'auditeur, un stat block 2024 officiel que le validator doit déclarer conforme — test qui échouerait aujourd'hui et c'est tout l'intérêt). Le skill-creator du user en fait déjà ; l'industrialiser par skill.
17. **`FEEDBACK.md` par skill** — la boucle mémoire per-skill existe côté utilisateur (MEMORY.md) mais rien dans le repo ; les déclenchements ratés (le problème n°1 : collisions de triggers) ne sont mesurés nulle part.

---

## Ce que je ferais en premier

Si une seule journée : la **passe de fact-checking des tables mécaniques** (§2) + les **4 références fantômes**. Ce sont les deux chantiers qui séparent « outil impressionnant » de « outil digne de confiance » — et tout le reste du système (director, bestiary-builder, conversions) hérite silencieusement de ces fondations. `feat-creator` prouve que le niveau d'exactitude visé est atteignable ; il faut juste l'appliquer aux six skills qui ne l'atteignent pas encore.
