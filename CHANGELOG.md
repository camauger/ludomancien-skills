# Changelog

Le format suit [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/) et le projet adhère au [versioning sémantique](https://semver.org/lang/fr/) par plugin.

## [1.10.0] — 2026-12-02

`scenario-writer` demande d'emblée les outils de MJ et les vérifications que les révisions de quatre scénarios ont dû ajouter après coup.

### Modifications

- Plugin `ttrpg-creation` (1.6.3 → **1.7.0**, MINOR) — `skills/scenario-writer/SKILL.md` :
  - Architecture : nouvelle section *GM Quick Reference* (une page : horloges, qui est où et quand, chiffres clés), écrite depuis le texte fini.
  - Étape 10 : encadré « If the PCs break the schedule » pour chaque événement à heure fixe, et encadré magie calibré sur le niveau du groupe (sorts qui court-circuitent l'enquête ou le casse, avec leur arbitrage).
  - Flowchart facultatif : Mermaid ne s'affiche ni en DOCX ni en IDML, où il sort en code brut ; pour l'impression, une liste de scènes ou rien.
  - Annexe technique : les monstres standard se citent par le nom exact du bloc 2024 (nom SRD 5.2.1 sous CC-BY), jamais par numéro de page d'un livre imprimé.
  - Quality Checklist : huit points de plus. Quick Reference ; réconciliation des comptes (une valeur par grandeur, toutes les mentions d'accord) ; groupe chiffré nommé en entier ; encadré d'horaire ; encadré magie ; chaque règle, sort ou état cité vérifié contre le texte 2024 ; budget de longueur de 3 750 mots par heure de jeu, 15 000 au plus pour un one-shot de 4 h, annexes comprises ; flowchart adapté au format.
- `marketplace.json` : version bumpée à **1.10.0**.

### Pourquoi

Audit du pipeline d'aventures du 2026-12-02 (projet `adventures`, quatre scénarios révisés à l'automne). Les quatre ont reçu leurs outils de MJ en révision (fiche de référence, procédures, listes de PNJ de groupe) ; trois sur quatre dépassaient la durée annoncée (15 400 et 27 200 mots pour 4 h) ; des règles 2024 étaient citées de travers hors des blocs de stats (*Bless* sur un test de caractéristique, désarmement) ; et comptes et horaires se contredisaient dans les quatre. Mermaid devait être retiré de chaque export imprimé.

## [1.9.1] — 2026-11-28

`ttrpg-publication-director` s'aligne sur ce que la plateforme permet réellement à un sous-agent : il écrit chaque stage sur disque, parallélise par de vrais sous-agents au lieu d'appels Skill « parallèles », et ne suppose plus qu'il peut questionner l'utilisateur en cours de route.

### Modifications

- Plugin `ttrpg-editorial` (1.4.2 → **1.4.3**, PATCH) — `agents/ttrpg-publication-director.md` :
  - Nouvelle section *Audit Directory* : un dossier `<manuscript-slug>-audit/` avec un fichier par stage (`00-triage.md` à `stage-7-market.md`, statut `complete` / `skipped` / `stalled`), `report.md` pour le rapport final (enregistré par la session principale quand le directeur tourne en sous-agent, Claude Code pouvant refuser ce fichier à un sous-agent), et la synthèse croisée relue depuis ces fichiers. Un stage `complete` est réutilisé à la relance si le manuscrit n'a pas changé.
  - Parallélisation : les appels Skill ne tournent jamais en parallèle (chaque skill se charge dans le même contexte). Les stages 2 et 3 (et 6 avec 7) passent par deux appels `Agent` concurrents qui écrivent leur fichier de stage et ne renvoient qu'un résumé ; les décisions restent au directeur. Si l'outil Agent n'est pas disponible (limite d'imbrication), retour au séquentiel. `Agent(general-purpose)` est ajouté aux `tools:`.
  - Triage : un sous-agent n'a pas AskUserQuestion. Le directeur infère ce qu'il peut, applique les défauts documentés, et s'il manque une entrée qui change le pipeline (souvent l'intention de publication), il finit son tour avec les questions et reprend quand la session principale le relance. Même règle pour un stage bloqué (`Status: stalled`).
- `marketplace.json` : version bumpée à **1.9.1**.

### Pourquoi

Lancé par l'outil Agent (le cas normal), le directeur accumulait sept SKILL.md (environ 21 500 mots), le manuscrit et toutes les sorties de stage dans un seul contexte, sans trace sur disque. Il promettait aussi une parallélisation que l'outil Skill ne fournit pas, et un dialogue de triage qu'un sous-agent ne peut pas tenir. Règles vérifiées dans la documentation de Claude Code (sub-agents, skills) le 2026-11-28.

## [1.9.0] — 2026-11-01

Les trois suivis laissés ouverts par la 1.8.0 sont livrés. Le garde anti-contradiction cesse de reconnaître des *phrases* pour reconnaître des *affirmations* : couverture de la paraphrase, couverture du français, et lecture des lignes coupées par le retour à la ligne — trois angles morts d'une même cause. `check_referenced_files` sort du seul `SKILL.md` et lit enfin le contenu des `references/*.md`. Deux plugins touchés (corrections de contenu), marketplace bumpé en 1.9.0.

### Modifications

- Infrastructure du dépôt (racine, pas un plugin) :
  - `scripts/test_canonical_facts.py` — les neuf faits canoniques étaient écrits contre le libellé exact des 28 contradictions trouvées à la construction du garde. Trois élargissements systématiques :
    - **Paraphrase.** Chaque fait porte désormais un cas de paraphrase anglaise dans `PARAPHRASE_CONTRADICTIONS`, et un test de couverture échoue si un fait est ajouté sans le sien. Le trou n'est plus refermable en silence.
    - **Français.** Six faits sur neuf étaient anglais seulement, dans un dépôt qui livre un plugin `jdr-fr` et maintient des tables de vocabulaire EN→FR. Les motifs français sont pris dans ces tables (`actions de repaire`, `Immunités aux états`, `Attaque d'arme au corps à corps`), pas inventés ; les marqueurs de contexte autorisé parlent français à leur tour (`hérité`, `motif 2014`, `n'ajoutez pas`) — un garde qui déclenche sur du texte français mais n'accepte que des étiquettes anglaises condamnerait les blocs Legacy correctement labellisés en français. Même table de couverture, `FRENCH_CONTRADICTIONS`.
    - **Retour à la ligne.** Le Markdown du dépôt est coupé vers 72 colonnes : toute affirmation dont les deux moitiés tombent de part et d'autre de la coupure était invisible, quelle que soit la qualité de la regex. `scan_text` fait désormais correspondre chaque ligne jointe à sa suivante, en ne comptant que les correspondances qui *commencent* sur la ligne courante — une affirmation à cheval est signalée une fois, à la ligne où elle commence.
  - Le garde élargi a trouvé **15 sites**. Cinq étaient de vrais défauts (corrigés, voir les plugins ci-dessous), dix étaient du contenu correct dont les marqueurs nouveaux reconnaissent maintenant l'étiquetage. Discipline appliquée aux marqueurs : chacune des huit lignes que seul un marqueur *nouveau* excuse a été lue individuellement avant l'ajout du marqueur, et deux regex ont été resserrées plutôt qu'excusées — `Expected` nu disparaît (les tables du validateur disent « None expected at CR 1 », l'inverse de l'affirmation interdite) et l'alternative du multiplicateur XP exige désormais un verbe, parce que le dépôt nomme le multiplicateur 2014 en permanence pour le nier.
  - Portée du garde étendue de `plugins/` à `plugins/` + `examples/`. La galerie de régression versionnée est du contenu livré, tenu au même standard que les skills qui le produisent — et elle contenait un vrai défaut que la couverture française venait précisément de rendre détectable : le stat block français du Mire-faim portait une ligne `Immunités aux états` séparée, alors que 2024 fusionne immunités aux dégâts et immunités aux états sur une unique ligne `Immunités`. `docs/` reste délibérément hors portée : les plans et revues y citent les contradictions qu'ils existent pour corriger.
  - `scripts/validate.py` — nouveau `check_reference_docs` : les citations `references/*.md` et `scripts/*.py` écrites **à l'intérieur** des docs de référence sont contrôlées comme celles du `SKILL.md`. Ces docs sont chargés à l'exécution exactement comme un `SKILL.md`, se citent entre eux en permanence, et n'étaient jamais ouverts — c'est le trou qui avait laissé passer un chemin mort. 72 docs balayés, 16 citations vérifiées dans le corpus actuel, toutes résolues. Une citation est résolue depuis le dossier du doc ou n'importe quel ancêtre jusqu'à la racine du plugin, parce que le corpus emploie réellement les deux points de vue : 11 citations sont relatives au fichier (`../../../references/x.md`), 5 le sont à la racine du skill (`references/x.md`). Corrige au passage le message d'erreur des agents, qui situait la citation morte dans un `<plugin>/agents/SKILL.md` inexistant. La règle « citation hors du plugin » de la 1.8.1 passe dans la fonction commune `_check_citations` et couvre donc aussi ces docs : c'est dans l'un d'eux que se trouvait le troisième chemin vers `ttrpg-creation`. 68 tests (47 → 68).

- Plugin `ttrpg-creation` (1.6.2 → **1.6.3**, PATCH) :
  - `encounter-builder/references/encounter-types-2024.md` — l'échelle d'attitude était donnée à quatre crans finissant par `Helpful`, présentée comme du 2024 canon. Elle était coupée entre `Friendly` et `Helpful`, ce qui est précisément pourquoi elle avait survécu au garde. Remplacée par les trois attitudes 2024 (Hostile, Indifferent, Friendly) et l'action Influence, avec renvoi explicite à l'extension maison.
  - `encounter-builder/SKILL.md` — la structure de sortie des rencontres sociales imposait l'échelle maison à cinq crans sans label, alors que le même fichier la labellise correctement 260 lignes plus loin. Label posé au point d'usage.
  - `encounter-builder/references/social-and-exploration-protocols.md` — même échelle répétée sans label dans le gabarit de sortie ; label posé sur la ligne elle-même, où le MJ qui copie le gabarit le lit.
  - `monster-creator/references/trait-and-action-library.md` — une note 2024 correcte portait son étiquette hors de portée du garde ; reformulée pour que l'étiquette accompagne l'affirmation qu'elle étiquette.

- Plugin `ttrpg-editorial` (1.4.1 → **1.4.2**, PATCH) :
  - `adventure-converter/references/5e-to-pf2e-mapping.md` — le multiplicateur XP de groupe 2014 était décrit sous un titre « 5e Encounter Calibration » comme du 5e courant, contredisant le fait canonique des budgets additifs. Corrigé : budgets 2024 additifs, multiplicateur nommé comme règle 2014 à retirer en conversion.
  - `stat-block-validator/references/trait-vocabulary-2024.md` — le bloc expliquant le tell d'attaque 2014 français portait son `flag as legacy` en fin de phrase, hors de portée ; reformulé.

- `marketplace.json` : version bumpée à **1.9.0**.

### Pourquoi

Les trois suivis venaient du même constat, fait à la relecture de la 1.8.0 : le garde avait été écrit *à partir* des contradictions trouvées, donc il reconnaissait leur formulation plutôt que leur contenu. Un garde de cette forme est vert par construction le jour où on l'écrit et le reste tant que personne ne reformule — il ne protège pas de la prochaine contradiction, seulement du retour à l'identique des précédentes. Les trois élargissements le montrent : la même affirmation interdite, dite autrement (« expected to have Lair Actions »), dite en français (« actions de repaire obligatoires »), ou simplement coupée par un retour à la ligne, passait intégralement. Le troisième cas est le plus instructif — l'échelle d'attitude à quatre crans de `encounter-types-2024.md` n'a pas survécu parce que la regex était mauvaise, mais parce que le mot `Helpful` était tombé sur la ligne suivante. Les deux tables de couverture (`PARAPHRASE_CONTRADICTIONS`, `FRENCH_CONTRADICTIONS`) sont là pour que ce ne soit pas une passe ponctuelle : ajouter un fait sans son cas paraphrasé et son cas français fait échouer un test, donc le garde ne peut plus rétrécir sans qu'on le voie. Même logique pour `check_reference_docs` : le contrôle de références fantômes existait depuis la 1.7.0 mais ne lisait que la couche superficielle du contenu, ce qui suffisait à laisser passer un chemin mort dans un doc de référence — un contrôle qui ne couvre qu'une partie de sa cible donne la confiance d'un contrôle complet sans en donner la garantie.

## [1.8.1] — 2026-11-01

Correctif : une citation qui fonctionnait dans le dépôt mais pas une fois le plugin installé.

### Modifications

- Plugin `ttrpg-editorial` (1.4.0 → **1.4.1**, PATCH) :
  - `stat-block-validator` — les trois renvois à la baseline partagée (`SKILL.md`, deux occurrences ; `references/stat-block-format-2024.md`) passaient par un chemin relatif vers `ttrpg-creation`. Le cache d'installation insère un dossier de version sous chaque plugin (`cache/<marketplace>/<plugin>/<version>/`) : installé, le chemin ne menait nulle part, alors que `stat-block-format-2024.md` désigne cette baseline comme seule autorité sur l'ordre des champs. Les renvois nomment désormais le plugin, et le fichier de référence indique comment retrouver la baseline une fois installée.

- Infrastructure du dépôt :
  - `scripts/validate.py` refuse toute citation d'un `SKILL.md` qui se résout hors de son plugin (ancêtre le plus proche portant `.claude-plugin/`). Deux tests dans `scripts/test_validate.py`.

- `marketplace.json` : version bumpée à **1.8.1**.

## [1.8.0] — 2026-08-11

Le validateur de stat blocks cesse de définir sa propre version du layout MM 2024 et devient le second lecteur — jamais le second auteur — de la baseline partagée déjà utilisée par `monster-creator` ; lair actions, effets régionaux et actions mythiques deviennent Legacy opt-in dans tout `ttrpg-editorial`, cohérent avec `ttrpg-creation` depuis la 1.5.0 ; et un nouveau garde, `scripts/test_canonical_facts.py`, transforme en tests permanents les greps de vérification que la remédiation précédente lançait à la main puis jetait. Deux plugins touchés, marketplace bumpé en 1.8.0.

### Modifications

- Infrastructure du dépôt (racine, pas un plugin) :
  - Nouveau `scripts/test_canonical_facts.py` : une table de **huit faits canoniques 2024**, chacun avec une regex détectant l'affirmation *opposée*, qui scanne tous les `.md` sous `plugins/`. Un hit n'est excusé que si une phrase de labellisation précise (`legacy`, `flag as`, `2014 pattern`, `there is no`, …) apparaît sur sa ligne ou dans les trois lignes précédentes — des marqueurs larges comme un simple `2014` ou `dropped` ont été délibérément exclus après qu'une revue a démontré qu'ils masquaient de vraies contradictions non gardées dans la prose ordinaire (18 → 32 hits une fois resserrés). Le garde vérifie aussi que chaque puce de delta de la section 6 de la baseline partagée a bien son garde — la documentation et le garde ne peuvent plus dériver l'un de l'autre sans qu'un test échoue. 17 tests.
  - `scripts/validate.py` et la CI ne changent pas ; le nouveau garde s'exécute via `python -m unittest scripts.test_canonical_facts`, à côté des suites existantes.

- Plugin `ttrpg-editorial` (1.3.0 → **1.4.0**, MINOR) :
  - `stat-block-validator` — les trois blocs Lair Actions / Regional Effects / Mythic Actions cessent d'être des sous-en-têtes standards attendus par palier de CR : les quatre tables de paliers de `action-economy-audit.md` (Tier 1 à 4) et les trois sections dédiées de `stat-block-format-2024.md` portent désormais un label **Legacy, opt-in** uniforme, avec la règle explicite « valider un bloc soumis, ne jamais signaler son absence ». Un premier passage avait seulement *masqué* deux lignes Regional Effects au regard du garde (elles restaient lisibles comme contenu attendu) sans les corriger sur le fond — corrigé dans un second commit après relecture ligne par ligne des quatre tables.
  - La section rivale `## Field Order (Required)` (64 lignes, exigeant `Habitat` et `Treasure` comme champs de stat block et listant les trois blocs Legacy comme sous-en-têtes ordinaires) est supprimée. Elle est remplacée par un pointeur vers `plugins/ttrpg-creation/references/5e-2024-baseline.md` section 5 comme autorité unique, avec la règle que la baseline l'emporte en cas de désaccord. Les sous-sections `### Habitat` et `### Treasure` qui documentaient encore un format de champ (chaîne de syntaxe, exemples) sont retirées à leur tour, de même que les lignes correspondantes dans la fixture d'auto-test — une correction de suivi après qu'une relecture a montré qu'elles survivaient à la suppression du Field Order et contredisaient encore le nouveau pointeur. Le fichier ne conserve que ce qui lui appartient en propre : syntaxe des champs, gabarits de traits/actions, vocabulaire français, auto-test. La règle générale de casse des en-têtes (gras, title case, jamais tout capitales) perdue lors de la suppression du Field Order est restaurée comme paragraphe autonome.
  - 16 lignes corrigées à travers le plugin (`stat-block-validator/SKILL.md`, `stat-block-format-2024.md`, `trait-vocabulary-2024.md`, `adventure-converter/references/5e-to-osr-translation.md` et `5e-to-pf2e-mapping.md`, `ttrpg-playtest-orchestrator/references/system-adapters.md`) pour que la prose corrigeant ou expliquant une convention 2014 place son marqueur de labellisation à portée du garde — dont une vraie dérive : le tableau de vocabulaire français de `stat-block-format-2024.md` listait encore `Damage Immunities` / `Condition Immunities` séparés, contredisant le format fusionné que le même document décrit ailleurs. Deux lignes restent documentées telles quelles dans `known_sites` du garde plutôt que réécrites : un stat block Gobelin 2014 verbatim servant de source de départ à une conversion 5e → OSR, où reformuler le texte de jeu cité en falsifierait l'exemple.

- Plugin `ttrpg-creation` (1.6.1 → **1.6.2**, PATCH) :
  - 10 lignes reformulées sans changement de sens dans `references/5e-2024-baseline.md`, `monster-creator/SKILL.md`, `monster-creator/references/creature-types-and-tags-2024.md`, `spell-creator/SKILL.md`, `encounter-builder/SKILL.md` et `encounter-builder/references/social-and-exploration-protocols.md` : de la prose 2024 déjà correcte tombait sous une regex du nouveau garde parce que sa phrase de labellisation se trouvait juste hors de la fenêtre de trois lignes — reformulée pour que marqueur et correspondance partagent une ligne, sans toucher à aucune règle mécanique. Bump PATCH (« clarifications de doc » au sens de `CONTRIBUTING.md`) : aucun contenu généré par ces skills ne change, seule la documentation interne du skill est reformulée.

- `marketplace.json` : version bumpée à **1.8.0**.

### Pourquoi

Le validateur du marketplace aurait signalé comme défectueuse la sortie correcte de son propre générateur : `monster-creator` produit depuis la 1.5.0 des lair actions, effets régionaux et actions mythiques en option Legacy, conformément à leur suppression du Monster Manual 2024 — mais `stat-block-validator` les listait encore comme sous-en-têtes standards attendus par palier de CR, et sa propre section `## Field Order (Required)` redéfinissait tout le layout du stat block en parallèle de la baseline partagée, avec deux champs (`Habitat`, `Treasure`) que `monster-creator` ne produit même pas comme champs de stat block. La cause n'était pas une faute de frappe isolée mais une **seconde définition du layout** dans un autre plugin : deux sources de vérité qui pouvaient diverger silencieusement à chaque modification future de l'une sans que l'autre ne bouge. Le garde `test_canonical_facts.py` rend désormais cette classe de contradiction détectable en CI plutôt que par relecture ponctuelle — la vérification que la remédiation P0/P1/P2 (1.5.0 à 1.7.0) menait à la main, à coups de grep jetés après usage, est maintenant un test permanent qui échoue avant qu'une contradiction de ce genre n'atteigne un utilisateur. Le passage sur l'arbre réel a d'ailleurs immédiatement justifié cette discipline : 28 contradictions non gardées existaient déjà dans le dépôt au moment d'activer le garde — une vraie dérive de contenu (le tableau de vocabulaire français du validateur), 25 formulations correctes mais mal blindées contre le regex (dont les 10 reformulations de `ttrpg-creation` ci-dessus), et 2 lignes d'un stat block 2014 verbatim documentées telles quelles en `known_sites` plutôt que réécrites — aucune n'aurait été trouvée sans un scan mécanique de l'ensemble du dépôt.

## [1.7.0] — 2026-08-08

Phase P2 de la remédiation issue de la revue de designer du 2026-08-07 (`docs/revue-designer-2026-08-07.md`) : les scripts anti-tic promis par `urban-d100-encounters` §7.7 existent enfin, `scripts/validate.py` gagne quatre contrôles réels et attrape sa première référence fantôme dès son premier vrai passage, une CI GitHub Actions tourne sur chaque push/PR, les conventions de dépréciation et de fraîcheur des connaissances sont écrites et outillées, la galerie d'exemples devient une baseline de régression versionnée, et deux angles morts éditoriaux (pointeur mort de `settlement-toolkit-creator`, conflit de bannissement sur « Maren ») sont résolus. Trois plugins touchés, marketplace bumpé en 1.7.0.

### Modifications

- Plugin `ttrpg-tables` (2.0.0 → **2.1.0**, MINOR) :
  - `urban-d100-encounters` — les deux scripts anti-tic promis par la §7.7 mais absents existent enfin : `scripts/check_injection.py` détecte, entre deux champs ◇ (Gossip), tout run de **6 mots consécutifs ou plus** partagé — implémentation mécanique de la règle P1 de la §7.6 (« aucune phrase ◇ ne peut partager plus de 5 mots avec une autre »), échec bloquant (exit 1) ; `scripts/check_sensory_match.py` avertit quand un lieu nommé dans le champ ◈ (ou, à défaut, dans ► en repli) ne contient dans ses champs descriptifs aucun mot du lexique sensoriel associé à ce type de lieu, contrôle consultatif (exit 0 toujours, ne bloque jamais la sauvegarde). 21 tests unitaires (`test_checks.py`). Les deux scripts sont câblés dans `generate_encounters.py` (`run_post_generation_checks`, appelé en fin de `main()`) : sur le format de sortie actuel du générateur (table héritée Roll/Type/District/Time/Danger/Encounter, §10, gap de taxonomie documenté), c'est un no-op explicite et documenté — les checks parsent le format sept-champs (►◈●→◆◇∞, §6) et ne trouveront aucune entrée tant que la sortie n'est pas reformatée en conséquence ; le câblage est fait maintenant pour que la couverture démarre automatiquement dès ce reformatage, sans second point d'intégration à ajouter plus tard. Les deux CLI et le générateur partagent les mêmes formatteurs de rapport (`format_violation_report`, `format_mismatch_report`) — un changement de présentation ne se fait qu'à un seul endroit.

- Infrastructure du dépôt (racine, pas un plugin) :
  - `scripts/validate.py` gagne quatre contrôles : les fichiers référencés par un `SKILL.md` (`references/*.md`, `scripts/*.py` cités) doivent exister sur disque (**erreur** sinon) ; chaque script `.py` d'un plugin doit compiler (`py_compile`, **erreur** sinon) ; une `description` de plus de 1536 caractères passe de **warning** à **erreur** — au-delà de cette longueur, le mécanisme de découverte de Claude Code tronque silencieusement, ce n'est plus un simple défaut cosmétique ; un nom de skill entre backticks qui ne correspond à aucun skill connu du marketplace émet un **warning** (référence fantôme probable, scopé au contexte d'évidence — tag de frontmatter ou citation, pas un préfixe fortuit d'un nom externe). 23 tests unitaires (`scripts/test_validate.py`). Sur son premier vrai passage, le contrôle de références fantômes a attrapé un cas réel : `stat-block-validator` citait `bestiary-cohesion-auditor`, un skill qui n'existe pas — corrigé (note de scope reformulée pour ne plus ressembler à une invocation).
  - Nouveau `.github/workflows/validate.yml` : `validate.py` puis les deux suites de tests (23 + 21 = 44 tests) tournent sur chaque `push` et `pull_request`.
  - `CONTRIBUTING.md` documente deux conventions jusqu'ici tacites : **dépréciation** d'un skill (`status: deprecated`, description préfixée `DEPRECATED — `, corps réduit à un renvoi, retrait physique seulement au prochain MAJOR — convention déjà appliquée en pratique à `random-encounter-creator` en P0, maintenant écrite et outillée par un warning de `validate.py`) ; **fraîcheur des connaissances** (`last-verified: YYYY-MM` en frontmatter pour tout skill dépendant d'une plateforme tierce mouvante, warning de `validate.py` passé 6 mois — consultatif, jamais bloquant). La convention de fraîcheur est maintenant estampillée sur les trois skills Midjourney (`midjourney-prompt-generator`, `midjourney-prompt-auditor`, `tarot-card-portrait`, `last-verified: 2025-04`) et sur `digital-product-evaluator` (`last-verified: 2026-01`).

- `examples/` : nouveau champ de frontmatter `plugin-version` (ajouté à `TEMPLATE.md` et documenté dans `examples/README.md`) — la version du plugin déclarée dans son `plugin.json` au moment où l'output a été généré, pas la version courante. Ce champ transforme la galerie curée en **baseline de régression** : un exemple estampillé peut être comparé à une régénération du même prompt pour rendre visible une dérive de ton, de structure ou de discipline. L'exemple `feat-creator-dons-zarathar.md` est rétroactivement estampillé `plugin-version: 1.4.0`.

- Plugin `ttrpg-creation` (1.6.0 → **1.6.1**, PATCH) :
  - `settlement-toolkit-creator` — pointeur mort remplacé par une vraie section « Skill Integrations » déclarant les intégrations réelles : `faction-creator` (factions et tensions locales), `npc-creator` (les 3 PNJ majeurs qui ont besoin d'un traitement complet), `read-aloud-crafter` (polissage des descriptions de lieux en read-aloud table-ready), `urban-d100-encounters` (tables de rencontres aléatoires promises en Appendices pour un settlement urbain).

- Plugin `ttrpg-editorial` (1.2.0 → **1.3.0**, MINOR) :
  - `name-revision` — la liste de noms bannis passe d'un binaire à **trois niveaux** : Interdit (jamais, remplacement automatique), À justifier (fréquent mais acceptable avec une raison — convention de setting, source nommée, hommage délibéré), Fréquence surveillée (fine au cas par cas, on ne flague qu'un *pattern* récurrent, pas une occurrence isolée). Cette restructuration résout le conflit relevé par la revue : « Maren » était banni au niveau 3 tout en étant canon publié de la marque (voir `ttrpg-supplement-reviewer/references/brand-profiles.md` → « Published Canon Names ») — le nom est retiré de la liste et documenté comme exempté, avec la règle explicite que le canon publié échappe aux trois niveaux. « Lysander » dédupliqué (apparaissait simultanément au niveau 2 et au niveau 3). La contradiction entre le suffixe `-wen/-wenn` banni et « Nolwenn » (prénom breton authentique, pas un suffixe fantasy fabriqué) résolue par un test de provenance dans `naming-patterns.md` : le suffixe est banni quand il sert à fabriquer un nom depuis rien, pas quand il apparaît dans un nom réel attesté puisé via la Technique 1 (Real-World Etymology Mining). Bump **MINOR** plutôt que PATCH : trois niveaux d'application, une règle d'exemption globale pour le canon publié et un Revision Workflow réécrit (~80 lignes sur 3 fichiers) constituent un enrichissement substantiel du skill au sens de `CONTRIBUTING.md`, pas un simple ajustement.
  - `stat-block-validator` — référence fantôme à `bestiary-cohesion-auditor` corrigée (voir ci-dessus, attrapée par le nouveau contrôle de `validate.py`).
  - `digital-product-evaluator` — `last-verified: 2026-01` ajouté (voir ci-dessus).

- `marketplace.json` : version bumpée à **1.7.0**.

### Pourquoi

P2 outille ce que P0 et P1 ont corrigé : les promesses de la documentation deviennent vérifiables par la machine plutôt que par relecture humaine — une référence à un fichier ou un script inexistant, un script qui ne compile pas, ou une description tronquée silencieusement au-delà de 1536 caractères sont désormais des erreurs que `validate.py` attrape avant qu'elles n'atteignent un utilisateur, alors qu'auparavant seule une revue de designer ponctuelle (comme celle du 2026-08-07) les révélait. La validation devient également **contractuelle** via la CI : elle tourne sur chaque push et pull request, pas seulement quand quelqu'un pense à lancer le script localement. Et le dépôt gagne ses **premiers tests unitaires réels** — 44 au total (23 pour `validate.py`, 21 pour les scripts anti-tic) — là où P0 et P1 avaient corrigé des erreurs factuelles et des contrats d'interface sans filet de non-régression automatisé. La fraîcheur des connaissances émet actuellement **4 warnings attendus** (`digital-product-evaluator` et les trois skills Midjourney, savoir de plateforme tierce qui se périme sans que le skill lui-même ait changé) — ce sont des avertissements consultatifs, pas des erreurs : ils signalent une revérification à planifier, ils ne bloquent jamais `validate.py` ni la CI. Contrairement à P0 (erreurs factuelles visibles dans un output livré) et P1 (contrats entre composants), les défauts que P2 corrige étaient des trous dans le filet de sécurité lui-même — le genre de trou qui laisse les deux phases précédentes se reproduire silencieusement à la prochaine modification si rien ne les attrape mécaniquement. Cette release clôt les trois phases de la remédiation issue de la revue du 2026-08-07.

## [1.6.0] — 2026-08-08

Phase P1 de la remédiation issue de la revue de designer du 2026-08-07 (`docs/revue-designer-2026-08-07.md`) : contrat de sortie éditorial normalisé, handoff architecte → writer réparé, baseline mécanique partagée, stage de conformité, triangle Midjourney réconcilié, playtest honnête, jdr-fr protégé et francisé. Quatre plugins touchés, marketplace bumpé en 1.6.0.

### Modifications

- Plugin `ttrpg-editorial` (1.1.0 → **1.2.0**, MINOR) :
  - `references/output-contract.md` — contrat de sortie plugin-wide, écrit et opposable : sévérités unifiées **Critical / High / Medium / Low / Info** ; verdicts de skill unifiés **Ready / Ready with Caveats / Conditional / Major Revision**, mappés un-à-un sur les verdicts de launch du director (Launch-Ready / Launch-Ready with Caveats / Conditional / Major Revision Required) ; métrique `cliche_density` définie et produite par `ttrpg-cliche-buster` en mode AUDIT (jusqu'ici citée par le director sans qu'aucun skill ne l'émette) ; seuil de clustering de DC unifié à **>50 %** (auparavant >40 % dans `editorial-tic-auditor` et >60 % dans `ttrpg-supplement-reviewer`, deux valeurs divergentes pour le même contrôle). Le contrat est appliqué aux 8 skills du plugin et au director : les critères de décision par stage du director citent désormais des sorties que les skills émettent réellement, plus une exception documentée (le verdict de Pass 4 du playtest, échelle propre au playtest, reporté en parallèle des sévérités et non substitué aux quatre labels).
  - Nouveau **Stage Conformité** — `references/compliance-checklist.md` : quatre blocs (licences — SRD 5.1 en CC-BY-4.0 *ou* OGL 1.0a comme instrument alternatif valide, SRD 5.2 en CC-BY-4.0, ORC pour PF2e + politique Paizo distincte de la licence, licences OSR/tierces vérifiées système par système ; déclaration de contenu IA DriveThruRPG ; avertissements de contenu et outils de sécurité de table ; accessibilité). Câblé comme **Axe 6** (« Publication Compliance ») de `ttrpg-supplement-reviewer`, le verdict global de la revue devenant l'**Axe 7** ; câblé comme **Stage 5b** (« Conformité ») du director, jamais sauté quand l'intention est commerciale (DriveThruRPG / itch.io / Ko-fi / Kickstarter), pouvant tourner allégé (licence + déclaration IA seulement) pour un usage GM personnel. `digital-product-evaluator` reçoit une sous-section bloquante (déclaration IA + mentions de licence côté fiche produit, distincte du contenu interne du PDF audité par l'Axe 6) et ses chiffres PWYW sont réconciliés à une seule fourchette datée (au lieu de valeurs divergentes selon les sections).
  - `ttrpg-playtest-orchestrator` — le rapport déclare désormais les limites de la simulation dans **chaque** rapport, et cette garantie est appliquée en code (`render_report()` dans `scripts/playtest_orchestrator.py` écrit la section « Limits of This Simulation », pas seulement documentée dans le SKILL.md) ; interdiction explicite d'annoncer un scénario « playtesté » sur cette seule base ; persona **Chaos** optionnel (`--chaos`, off par défaut) qui ne coopère pas comme les cinq personas standards ; mini-passe d'utilisabilité GM ajoutée à la Pass 1 mécanique.
  - `stat-block-validator`, `adventure-converter`, `editorial-tic-auditor`, `name-revision` — alignés sur le contrat de sortie (délégation de sévérités inchangée en substance, vocabulaire unifié).

- Plugin `ttrpg-creation` (1.5.0 → **1.6.0**, MINOR) :
  - `scenario-writer` — consomme désormais le *Scenario Design Brief* produit par `scenario-architect` : chaque champ du brief est mappé à un consommateur explicite dans le skill, avec la règle « ne jamais re-décider silencieusement un tradeoff verrouillé » (jusqu'ici le writer ignorait la structure du brief et pouvait recréer ses propres choix). Gagne deux nouveaux templates structurels : **Heist** et **Time-pressure**.
  - `scenario-architect` — pose désormais des questions de bornes de contenu (lines/veils, contenu mature, outils de sécurité) en Stage 2 ; fusionne ses anciens Stages 4 et 7 (Structure Pattern + Pillar Mix, et Set Pieces + Encounter Shortlist) — l'agent passe de sept à **six stages**.
  - Nouvelle référence partagée `references/5e-2024-baseline.md` — conditions, types de dégâts, patterns de recharge, table unique CR→XP→PB, layout MM 2024, et les deltas 2024 (surprise = Désavantage à l'initiative, potion = Bonus Action, lair/regional actions supprimées, Immunities fusionnées, budgets d'encounter additifs, trois attitudes sociales + Influence). Les quatre bibliothèques d'effets (feat, spell, magic-item, monster) ne redéfinissent plus ces mécaniques partagées chacune à sa façon — elles renvoient à la baseline.
  - `encounter-builder` — budgets purement additifs (2024, multiplicateur de groupe supprimé), le budget journalier 2014 remplacé par une guidance de rythme maison explicitement labellisée comme telle (« house pacing »), surprise 2024 et une note de budget d'objets magiques intégrées.
  - Doctrine de lecture à voix haute unifiée entre `read-aloud-crafter`, `dungeon-creator` et `encounter-builder` : trois modes **Flash / Standard / Set-piece**, plus une règle de préservation des indices (aucun indice mécanique perdu dans le passage en prose).

- Plugin `ttrpg-print` (1.0.1 → **1.1.0**, MINOR) :
  - Triangle Midjourney réconcilié : référence partagée `references/filter-navigation.md` entre `midjourney-prompt-generator`, `midjourney-prompt-auditor` et `tarot-card-portrait` ; les exemples des skills générateur et tarot sont désormais conformes aux propres checks de l'auditeur, et les deux skills prescrivent explicitement de faire tourner l'auditeur avant de dépenser des crédits Midjourney (jusqu'ici les trois skills du triangle pouvaient se contredire).
  - `--v 7` dépinné (n'est plus présenté comme un défaut figé) ; `last-verified: 2025-04` et une instruction de vérification de version ajoutées aux trois skills — les paramètres et disponibilités de Midjourney évoluent plus vite que le contenu écrit.
  - `midjourney-prompt-auditor` — les sept checks structurels sont pondérés (checks 1/2/6 Blocking, 3/5/7 Advisory, 4 Contextual) avec un verdict generate / fix-first / rewrite, plus une House Style Checklist générique injectable par produit.

- Plugin `jdr-fr` (1.0.0 → **1.1.0**, MINOR) :
  - `mots-rares-jdr` — porte bloquante de vérification dictionnairique : le mot doit être confirmé dans un dictionnaire de référence (CNRTL/TLFi, ou Littré) avant rédaction — étape bloquante, on ne rédige pas sans elle ; phrasé prudent imposé en cas d'incertitude, jamais une étymologie non sourcée présentée comme un fait. Ajout d'un contrôle de doublon avant rédaction et d'un bloc SEO (slug, meta description, gabarit de titre, tags de genre, liens internes).
  - `fanzine-advice` — entièrement passé en français avec exemples francophones ; règle d'authenticité : anecdotes réelles sollicitées auprès de l'auteur, sinon les scènes doivent être étiquetées composites — jamais un souvenir à la première personne fabriqué et présenté comme vécu.

- `marketplace.json` : version bumpée à **1.6.0**.
- `README.md` : `ttrpg-supplement-reviewer` corrigé de 6 à **7 axes** (writing, mechanics, table utility, structure, brand, compliance, verdict) ; `ttrpg-publication-director` corrigé pour inclure le **Stage 5b Conformité** (7 stages + Stage 5b : Cliché → Mécanique → Style → Playtest → Éditorial → Conformité → Conversion → Marché) ; `scenario-architect` corrigé de sept à **six stages** avec les bornes de contenu intégrées au Stage 2, conformément au README du plugin `ttrpg-creation` déjà à jour.

### Pourquoi

P1 ferme les contrats d'interface et les angles morts identifiés par la revue du 2026-08-07 (`docs/revue-designer-2026-08-07.md`) : le director orchestrait des sorties que les skills n'émettaient pas (une métrique de densité de clichés qu'aucun skill ne produisait, des verdicts « Publish / Conditional / Major Revision / Reject » que le reviewer n'a jamais émis), l'architecte produisait un brief que le writer ne savait pas lire (chaque tradeoff verrouillé en amont pouvait être silencieusement re-décidé en aval), quatre bibliothèques d'effets redéfinissaient chacune à sa façon les mêmes mécaniques 2024 (risque de dérive entre feat/spell/magic-item/monster à chaque mise à jour future), et rien ne couvrait licences, déclaration de contenu IA, sécurité de table ni accessibilité avant publication commerciale — un trou qui expose légalement et éditorialement un produit vendu sur DriveThruRPG. Contrairement à P0 (erreurs factuelles visibles dans un output livré), les défauts de P1 sont des défauts de *contrat entre composants* : invisibles tant qu'on regarde un skill isolément, mais qui cassent le pipeline dès qu'on l'utilise bout en bout comme le marketplace le promet. Cette release ferme ces angles morts avant d'attaquer l'outillage et le durcissement prévus en P2.

## [1.5.0] — 2026-08-08

Phase P0 de la remédiation issue de la revue de designer du 2026-08-07 (`docs/revue-designer-2026-08-07.md`) : conformité 2024 factice corrigée, références fantômes écrites, fusion `ttrpg-tables` exécutée. Quatre plugins touchés, marketplace bumpé en 1.5.0.

### Modifications

- Plugin `ttrpg-creation` (1.4.0 → **1.5.0**, MINOR) :
  - `monster-creator` — le stat block généré passe du gabarit 2014 remaquillé au vrai layout MM 2024 : ligne Initiative, bloc de caractéristiques 4 colonnes (Ability/Score/Mod/Save) au lieu de Saves séparées, ligne Immunities fusionnée (dégâts + conditions), ligne Gear, CR affiché en « CR X (XP Y ; PB +Z) ». Lair actions, effets régionaux et actions mythiques — présentés comme obligatoires dès CR 5+ — sont rétrogradés en option « Legacy » explicitement labellisée, conformément à leur suppression du MM 2024.
  - `cr-design-protocol-2024.md` — table de PV reconstruite avec une colonne B « médiane des monstres publiés » (recommandée), distincte de la colonne A (cibles de construction DMG 2014, conservée pour référence/cross-check) ; aux CR bas, la colonne A visait des monstres nettement trop résistants (ex. CR 1 : bande DMG 2014 vs 15–35 PV réellement observés dans les monstres publiés).
  - `combat-roles.md` — environ 28 exemples de CR corrigés dans le document de calibration (dérives allant jusqu'à huit crans, ex. Roper « CR 15 » → CR 5 réel, Ogre « CR 1 » → CR 2 réel).
  - `magic-item-creator` — tables alignées sur le DMG 2024 : armure +1/+2/+3 = Rare/Very Rare/**Legendary** (au lieu de Uncommon/Rare/Very Rare), échelle de bouclier scindée de celle de l'armure, table de rareté des scrolls corrigée (bandes 2014 remplacées par le mapping DMG 2024 par niveau de sort), prix de base 2024, potions passées en Bonus Action (2024), système de slots corporels supprimé (règle 3.5/PF sans équivalent 5e), neuf catégories standard (au lieu de huit annoncées pour neuf listées).
  - `spell-creator` — benchmarks vérifiés contre le PHB 2024 : Magic Missile corrigé en 3×(1d4+1) dégâts de force (au lieu de « 4d6 perforant »), Meteor Swarm en 20d6+20d6 par créature (au lieu de « 40d6 split »), douze classes et huit listes de sorts (au lieu de treize classes), étiquette de mise à l'échelle renommée de « At Higher Levels » (2014) en « Using a Higher-Level Spell Slot » (2024), table de benchmark de soins ajoutée.
  - `backgrounds` — reconstruit sur la vraie structure PHB 2024 : Ability Scores + Origin Feat + 2 compétences fixes + un outil + choix d'équipement A-ou-B. La Background Feature et les tables de traits/idéaux/liens/défauts (structure 2014, supprimée en 2024) deviennent une option « Legacy » explicitement labellisée. La conception d'un Origin feat custom est déléguée à `feat-creator`. Le feat Alert corrigé pour la version 2024.
  - `npc-creator` — gabarits convertis en syntaxe MM 2024 (« Melee Weapon Attack » etc. remplacés) ; les formules de CR inventées, qui auraient échoué au propre `stat-block-validator` du marketplace, sont supprimées et déléguées à `monster-creator`/`stat-block-validator`.
  - `feat-creator` — Boon of Fate corrigé de d10 à **2d4** (seule erreur factuelle relevée dans ce skill).

- Plugin `ttrpg-editorial` (1.0.0 → **1.1.0**, MINOR) :
  - `ttrpg-supplement-reviewer` — les trois références fantômes chargées par le skill (`brand-profiles.md`, `system-mechanics.md`, `stat-block-validation.md`) sont résolues : `brand-profiles.md` et `system-mechanics.md` sont écrits, l'axe 2 (validation mécanique) délègue désormais explicitement à `stat-block-validator` plutôt que de référencer un fichier inexistant.
  - `editorial-tic-auditor` — `references/tic-library.md`, promis mais absent, est écrit : 36 entrées formalisées couvrant les dix familles de tics (S/P/V/D/M/A/R/F/O/G).
  - `stat-block-validator` — le validateur audite désormais le vrai layout MM 2024 (Initiative, bloc Mod/Save 4 colonnes, Immunities fusionnées, ligne Gear) au lieu du format 2014 qu'il imposait jusqu'ici — ironie relevée par la revue : le validateur de conformité 2024 aurait recalé un vrai stat block du MM 2024. La provenance de la table CR est explicitée (méthode DMG 2014, jusqu'ici étiquetée « 2024 » à tort). Corrections arithmétiques diverses, sévérités unifiées sur une échelle unique Critical/High/Medium/Low/Info (au lieu de nomenclatures divergentes selon les checks), fixture d'auto-test ajoutée, vocabulaire d'attaque 2024 renforcé dans le check 5 (vocabulaire).
  - `adventure-converter` — Channel Divinity corrigé pour la version 2024 (2 emplois niveau 2, 3 au niveau 6, +1 par repos court) ; un contrôle par `stat-block-validator` est désormais posé en porte de sortie du chemin de conversion 2014 → 2024.

- Plugin `ttrpg-tables` (1.0.0 → **2.0.0**, MAJOR) :
  - Fusion annoncée depuis la release précédente mais jamais exécutée : exécutée dans cette phase. `random-encounter-creator` est marqué **DEPRECATED** (redirection vers `urban-d100-encounters` dans sa description et son SKILL.md) ; le script Python d'orchestration et les références de variété/gabarits sont rapatriés sous `urban-d100-encounters`.
  - Table de correspondance reconstruite : les 6 types hérités de `random-encounter-creator` sont mappés sur les 11 thèmes de `urban-d100-encounters`.
  - Doctrine des PNJ nommés réconciliée entre les deux skills (le `SYSTEM_PROMPT` du script inclut désormais cette doctrine).
  - Corrections du script : `--model` devient un argument requis (au lieu d'un défaut silencieux), `max_tokens` porté à 16000, suivi de variété au mot entier (au lieu d'un matching partiel bruyant), spécifications de batch pilotées par les cibles (`targets`), `focus_district` injecté dans le prompt.
  - Bump **MAJOR** parce qu'un skill du plugin passe au statut déprécié — changement de contrat public au sens du contrat de stabilité défini en v1.0.0.

- Plugin `ttrpg-print` (1.0.0 → **1.0.1**, PATCH) :
  - `ttrpg-print-design` — reliure piqûre à cheval (saddle-stitch) corrigée : nombre de pages divisible par **4** (une feuille pliée produit 4 pages), au lieu de « divisible par 2 ». La règle « divisible par 2 » ne s'applique qu'à la reliure dos carré-collé (perfect binding) — la confusion entre les deux reliures inversait la règle réelle, une erreur qui, en production réelle, se traduit par un refus d'imprimeur.
  - Couverture d'encre POD (print-on-demand) plafonnée à environ 240 %, conformément aux limites usuelles des presses numériques.

- `marketplace.json` : version bumpée à **1.5.0**.
- `README.md` : la ligne `ttrpg-tables` du tableau de skills marque désormais `random-encounter-creator` comme **DEPRECATED** avec renvoi vers `urban-d100-encounters` ; le décompte global reste à 28 skills (le skill déprécié existe toujours, juste retiré de l'usage actif).

### Pourquoi (remédiation revue designer)

La revue de designer du 2026-08-07 (`docs/revue-designer-2026-08-07.md`) a identifié trois maladies systémiques minant la promesse centrale du marketplace (« publication-ready, 2024 rules ») : une **conformité 2024 inégale et parfois factice** (le cas le plus grave étant `stat-block-validator`, qui recalerait un vrai stat block du MM 2024 qu'il est censé valider), des **références fantômes** chargées par plusieurs skills éditoriaux mais jamais écrites (le modèle improvise silencieusement à chaque trou — exactement le comportement que ces skills prétendent éradiquer), et une **fusion `ttrpg-tables` annoncée en pied de page mais jamais exécutée**. P0 traite ces trois chantiers en priorité absolue parce qu'ils sont, contrairement aux chantiers de contrat d'interface (P1) ou d'outillage (P2), directement visibles dans l'output livré à un utilisateur final : un stat block, un objet magique ou un sort produits par ces skills contenaient jusqu'ici des erreurs mécaniques vérifiables contre les livres officiels. Cette release restaure la crédibilité factuelle de la promesse 2024 avant d'attaquer les couches de contrat plus profondes prévues en P1.

## [1.4.0] — 2026-06-10

### Ajouts

- Plugin `ttrpg-creation` (v1.4.0) : `feat-creator` — trois nouvelles familles de briques dans `references/feat-effect-library.md`, issues du premier corpus d'usage réel (les 10 dons Zarathar, `examples/feat-creator-dons-zarathar.md`) :
  - **Information Bricks** — closed oracle (étalon *Augury*, sortie ambiguë obligatoire), detection at range (catégorie nommée, passif seulement si rare), intent reading (fait défini d'avance, jet opposé, jamais de DD fixe), diagnostic (données mécaniques honnêtes). Monnaie de calibrage : questions fermées par repos (1/repos long ≈ ½ feat).
  - **Bond & Companion Bricks** — shared senses (3 knobs : fréquence / action / cécité propre), telepathic tether (le contenu coûte plus que la portée), positional rider (vendre un angle, jamais l'avantage brut — anti-modèle Pack Tactics), the bond's price (clauses de rupture écrites, la moitié défensive du budget). Règle de famille : le compagnon de feat est un capteur, jamais un attaquant.
  - **Debt & Observance Bricks** — observance gate (acte scénique vérifiable), capped inventory (plafond BM, contenu sans valeur mécanique, rétention scalant avec le stock), non-gold currency (fourchette de valeur obligatoire en Design Notes), debt hook (zéro math, la dette appartient au MJ). Règle de famille : ces régulateurs remplacent les patterns standard, jamais d'empilement.

### Pourquoi (la boucle galerie → références)

C'est la première itération du mécanisme prévu par `examples/README.md` : un output curé qui sert de point d'ancrage à un enrichissement de `references/`. Les 10 dons Zarathar ont révélé que la bibliothèque d'effets ne couvrait ni l'information comme bénéfice, ni le compagnon-capteur, ni les régulateurs narratifs de ressource — trois familles que l'usage réel produit spontanément et que le homebrew calibre mal faute d'étalons (l'information ne se mesure pas en DPR). Chaque section se clôt sur un renvoi vers l'exemple curé. Les Drawback riders (malédictions), signature du format maison Zarathar, restent volontairement hors du skill générique.

## [1.3.0] — 2026-06-10

### Ajouts

- Plugin `ttrpg-creation` (v1.3.0) : **vingt-huitième skill du marketplace**.
  - `feat-creator` — dons custom D&D 5e 2024, format PHB 2024, publication-ready. Couvre les quatre catégories du PHB 2024 : Origin feats (niveau 1 via background, sans prérequis ni ASI), General feats (niveau 4+, +1 ASI inclus — la structure half-feat universelle de 2024), Fighting Style feats (prérequis : trait Fighting Style, sans ASI), Epic Boons (niveau 19+, ASI jusqu'à 30). Un feat par appel ou set thématique de 2-4 feats liés (ex. chaîne d'un ordre de chevalerie : 1 Origin + 2 General + 1 Epic Boon) avec audit de stacking intra-set. Workflow en six étapes : Concept & Name → Category & Prerequisites → Mechanical Design (2-3 benefits max, un seul signature) → Calibration (protocole en 5 étapes contre 2-3 feats officiels *nommés*, verdict d'une ligne obligatoire) → PHB 2024 Text (vocabulaire 2024 strict, syntaxe 2014 interdite) → Lore & Plot Hooks. Livrable : entrée PHB + Design Notes (verdict de calibrage) + origine + practitioner notable + 1-2 hooks. Quatre références chargées à la demande : `feat-categories-2024.md` (anatomie des 4 catégories, exemples officiels décortiqués, arbre de routage), `power-budgets-and-benchmarks.md` (monnaie « +1 ASI ≈ ½ feat », floor/ceiling par catégorie, valeurs quantifiées, interdits par catégorie), `feat-effect-library.md` (briques mécaniques réutilisables par pilier, patterns de ressources 2024, danger zone action economy, échelle de scaling Origin → General → Epic Boon), `balance-and-anti-patterns.md` (must-pick vs trap option, catalogue de 10 anti-patterns avec fix, audit de stacking, règles Repeatable, checklist finale). Boundary : les features de classe/sous-classe ne sont pas des feats (hors scope) ; `backgrounds` reste maître des backgrounds mais délègue la conception des Origin feats custom à `feat-creator` ; validation d'un supplément existant → `ttrpg-supplement-reviewer`. 2024 uniquement.

### Modifications

- `backgrounds` : la section Feat délègue désormais la conception complète d'un Origin feat custom à `feat-creator` (mention croisée, 1 ligne).
- `ttrpg-creation` : description étendue aux dons custom. Le plugin couvre maintenant 12 skills + 2 agents.
- `marketplace.json` : version bumpée à 1.3.0, description étendue, tag `feat` ajouté. Le marketplace compte maintenant 28 skills + 3 agents.
- `README.md` et `plugins/ttrpg-creation/README.md` : décompte mis à jour (28 skills), `feat-creator` ajouté aux tableaux.

### Pourquoi un skill dédié (pas une extension de backgrounds ou de spell-creator)

`backgrounds` crée des Origin feats en passant, mais sans discipline de calibrage : pas de benchmarks par catégorie, pas d'audit d'anti-patterns, et aucune couverture des General feats, Fighting Styles et Epic Boons — les trois catégories les plus demandées en homebrew après le niveau 1. `spell-creator` partage la philosophie (mécanique + narratif, calibrage contre du contenu officiel nommé) mais pas le domaine : la monnaie d'un feat est l'ASI et l'action economy, pas le spell slot. `feat-creator` reprend donc le squelette éprouvé de `spell-creator` (Before You Begin, workflow 6 étapes, références à la demande, boundary explicite) appliqué à la grammaire des feats 2024 — dont la structure half-feat universelle, spécificité 2024 que ni l'un ni l'autre ne documentait.

## [1.2.0] — 2026-05-19

### Ajouts

- Plugin `ttrpg-creation` (v1.2.0) : **troisième agent du marketplace** et premier orchestrateur de génération de set.
  - `bestiary-builder` — agent qui produit un bestiaire cohérent de 5-30 créatures (pas un monstre à la fois ; un *set* avec ecology partagée, prédateurs-proies, niches non-redondantes, traits récurrents). Pattern : orchestrateur de génération (contrairement à `scenario-architect` qui est un design partner dialogué, et `ttrpg-publication-director` qui est un orchestrateur d'audit). Huit stages séquentiels : (1) Triage & brief (theme / count / CR range / system / intent, plus anchor creatures et exclusions optionnels), (2) Coherence Framework (shared origin / predator-prey structure / niche assignments / recurring trait keywords / tone keywords / anti-theme — ce qui n'appartient pas), (3) Roster Planning (table pré-génération validée par l'utilisateur avant token-expensive generation), (4) Generation Loop (invocation `monster-creator` par entrée avec framework + roster slot + voisins déjà générés en contexte, génération en batchs de 3-5 avec audit entre batchs), (5) Cross-Creature Audit (niche duplication, framework drift, CR distribution, trait conflict, anti-theme violation, encounter mix feasibility, voice consistency), (6) Mechanical Validation optionnelle (`stat-block-validator` par créature, halt-on-catastrophic si >2 errors critiques), (7) Polish & Resolution (renommage, voice fix, trait keyword recovery, niche fix, mechanical fix), (8) Final Assembly (intro + diagramme prédateurs-proies ASCII/Mermaid + creature entries + encounter tables tiered + appendix). Discipline tokens : estimation prealable, batchs avec checkpoints, warning utilisateur avant grand set. Halt conditions documentées : CR range trop large (1/8 → 25 dans un même bestiaire), theme self-contradictory, count irréaliste (>30 = split en volumes), erreurs critiques en cascade (>2 = framework problem). Anti-patterns documentés : the 20-creature dump, the CR clustering, the niche collision, the framework dilution, the encounter unfeasibility, the kitchen sink, the framework smuggle (générer sans passer le framework à `monster-creator`), the single-pass audit, the publication-director mimic. Model : `opus` (orchestration multi-skill + raisonnement cross-créature). Tools : Read, Write, Edit, Glob, Grep, Bash, Skill, TaskCreate, TaskUpdate, TaskList, TaskGet. Fichier : `plugins/ttrpg-creation/agents/bestiary-builder.md`.

### Modifications

- `ttrpg-creation` : description et tags étendus (`orchestration` ajouté). Le plugin couvre maintenant 11 skills + 2 agents.
- `marketplace.json` : version bumpée à 1.2.0, description étendue au troisième agent. Le marketplace compte maintenant 27 skills + 3 agents.
- `README.md` : décompte mis à jour (27 skills + 3 agents), `bestiary-builder` ajouté au tableau *Agents* du plugin `ttrpg-creation`, structure du repo enrichie pour montrer les deux fichiers d'agent.
- `plugins/ttrpg-creation/README.md` : nouvelle entrée *Agents* + section *Quand utiliser quoi* enrichie pour distinguer `monster-creator` (un monstre) de `bestiary-builder` (set cohérent).

### Pourquoi un orchestrateur (pas juste un loop de monster-creator)

Générer 20 monstres avec 20 appels indépendants de `monster-creator` produit 20 stat blocks valides mais qui ne forment pas un *bestiaire* — pas d'écologie partagée, niches qui se dupliquent, traits récurrents absents, encounter table impossible à construire. `bestiary-builder` orchestre la même skill mais *en passant un framework partagé et les voisins déjà générés* à chaque appel, puis audite cross-créature pour rattraper les drifts. La valeur n'est pas dans la génération individuelle ; elle est dans le framework + l'audit + l'assembly. C'est aussi pour ça que l'agent fait du chunking explicite (batchs de 3-5 avec audit entre) — la cohérence se perd quand on génère 20 stat blocks d'affilée sans check.

### Trois agents, trois patterns distincts

Le marketplace contient maintenant trois agents avec trois patterns distincts :
- `ttrpg-publication-director` (ttrpg-editorial) — **orchestrateur d'audit**. Prend un manuscrit existant, le passe à travers les skills d'audit, synthétise un verdict.
- `scenario-architect` (ttrpg-creation) — **design partner dialogué**. Pas d'orchestration ; pure conversation sur 7 stages pour produire un brief.
- `bestiary-builder` (ttrpg-creation) — **orchestrateur de génération**. Génère un set cohérent en appelant `monster-creator` avec framework partagé, audit cross-batch.

Cette diversité de patterns est intentionnelle : les agents ne sont pas tous le même type de chose. Futurs agents pressentis : `campaign-prep-agent` (préparation hebdomadaire de session avec mémoire cross-sessions — pattern *mémoire persistante*, encore non explorée).

## [1.1.0] — 2026-05-19

### Ajouts

- Plugin `ttrpg-creation` (v1.1.0) : **deuxième agent du marketplace** et premier agent dans `ttrpg-creation`.
  - `scenario-architect` — agent de design itératif pour concevoir un scénario *avant* de l'écrire. Pas un orchestrateur de skills (contrairement à `ttrpg-publication-director`) : un design partner en dialogue. Sept stages séquentiels : (1) Seed (système / party / longueur / prémisse en une phrase), (2) Tone & Genre (registre fantasy, registre tonal, références optionnelles), (3) Antagonist & Stakes (qui pousse, conséquence d'échec, tick rate du clock), (4) Pillar Mix & Set Pieces (% combat/social/exploration, 1-3 scènes obligatoires), (5) Structure Pattern (node-based / mystery / dungeon / time-pressure / heist / siege / chase / hybrid avec strengths et risks documentés), (6) Key NPCs & Locations (3-5 de chaque, notes de stat block en une ligne — pas de stat blocks complets), (7) Encounter Shortlist & Synthesis (2-4 encounters load-bearing avec chemins alternatifs). Discipline de dialogue : 2-4 questions max par stage, recap d'état entre stages, détection de tensions cross-stage (genre vs antagonist, length vs scope, party level vs encounter difficulty, pillar mix vs structure pattern, set piece vs pattern). Halt conditions documentées (mismatch fondamental, prémisse structurellement impossible, design déjà complet, scope explosion). Anti-patterns documentés (wall of questions, silent drift, writing the scenario, premature lock-in, brainstorm explosion, completeness fetish, scenario-writer mimic). Output : un *Scenario Design Brief* Markdown structuré (technical card, premise, antagonist & faction pressure, stakes & clock, structure pattern, key NPCs, key locations, encounter shortlist, design tradeoffs locked in, open questions for scenario-writer) prêt à passer directement à `scenario-writer`. Model : `opus` (synthèse de design itératif). Tools : Read, Write, Edit, Glob, Grep, Skill, TaskCreate, TaskUpdate, TaskList, TaskGet (pas de Bash — l'agent ne lance rien). Boundary stricte : l'agent *designe*, `scenario-writer` *écrit*. Fichier : `plugins/ttrpg-creation/agents/scenario-architect.md`.

### Modifications

- `ttrpg-creation` : description et tags étendus pour refléter l'ajout du premier agent du plugin (`agent`, `design` ajoutés aux tags). Le plugin couvre maintenant 11 skills + 1 agent. Le README du plugin gagne une section *Agents* et une section *Quand utiliser quoi* pour clarifier le workflow `scenario-architect` → `scenario-writer`.
- `marketplace.json` : version bumpée à 1.1.0, description étendue au deuxième agent. Le marketplace compte maintenant 27 skills + 2 agents.
- `README.md` : décompte mis à jour (27 skills + 2 agents), nouvelle section *Agents* dans le tableau `ttrpg-creation`, structure du repo enrichie pour montrer `agents/` aussi dans `ttrpg-creation`.

### Pourquoi un agent de design (pas juste un skill enrichi)

`scenario-writer` produit une aventure complète en one-shot quand on lui donne un brief clair. Beaucoup de cas réels partent d'une idée vague (« heist dans une cité d'horlogerie », « one-shot Halloween avec un démon de paralysie du sommeil ») où le design n'est pas encore lock. `scenario-architect` couvre cet upstream : il extrait les paramètres critiques par dialogue, surface les tradeoffs aux moments de décision, détecte les incohérences cross-stage (le piège classique « cozy fantasy + meurtre d'enfant » qui passe inaperçu en one-shot), et produit un brief qui rend `scenario-writer` plus efficace en aval. C'est un design partner, pas un orchestrateur — il n'invoque pas d'autres skills, sa valeur est dans la qualité du dialogue et de la synthèse.

## [1.0.0] — 2026-05-19

Première release stable. Le marketplace couvre 27 skills et 1 agent orchestrateur répartis sur 5 plugins, avec une documentation complète (top-level README, per-plugin READMEs, CONTRIBUTING.md, galerie d'exemples curatée).

### Ajouts

- **`examples/`** — galerie curatée d'outputs réels jugés exemplaires. Pas de fixtures synthétiques ni de démos pré-écrites : le mainteneur dépose un output quand il le juge bon, frontmatter minimal (skill, plugin, date, why), output collé brut. Voir `examples/README.md` pour le mécanisme de curation et `examples/TEMPLATE.md` pour ajouter un nouvel exemple. La galerie sert à la fois de vitrine concrète pour un nouveau visiteur et de référence calibrée pour détecter une dérive future d'un skill.
- **`CONTRIBUTING.md`** — conventions complètes : philosophie skills vs agents, structure du repo, workflow d'ajout d'un skill (frontmatter, references/, validation), workflow d'ajout d'un agent (frontmatter avec tools/model, single-file), style et langue (français primaire, accents stricts, pas d'emojis), validation locale, versioning sémantique par plugin, style de commit, scope du marketplace.
- **5 READMEs par plugin** : `plugins/ttrpg-creation/README.md`, `plugins/ttrpg-editorial/README.md`, `plugins/ttrpg-tables/README.md`, `plugins/ttrpg-print/README.md`, `plugins/jdr-fr/README.md`. Chacun liste ses skills (et son agent pour `ttrpg-editorial`), explique le workflow type quand pertinent, et pointe vers le top-level README et CONTRIBUTING.md.

### Modifications

- **`README.md`** : structure du repo enrichie pour montrer `examples/`, `CONTRIBUTING.md`, et les READMEs par plugin. Nouvelle section *Exemples* pointant vers `examples/README.md`. Note explicite sur les READMEs et CONTRIBUTING.md.
- **Bumps de version vers v1.0.0** :
  - `marketplace.json` : 0.9.0 → 1.0.0
  - `plugins/ttrpg-creation/plugin.json` : 0.5.0 → 1.0.0
  - `plugins/ttrpg-editorial/plugin.json` : 0.5.0 → 1.0.0
  - `plugins/ttrpg-tables/plugin.json` : 0.1.0 → 1.0.0
  - `plugins/ttrpg-print/plugin.json` : 0.1.0 → 1.0.0
  - `plugins/jdr-fr/plugin.json` : 0.1.0 → 1.0.0

### Note sur la curation d'exemples (pivot pendant la release)

La version initialement prévue incluait un walkthrough synthétique de `ttrpg-publication-director` sur un manuscrit pré-écrit délibérément défectueux. Après réflexion, le format synthétique a été abandonné au profit d'une galerie curatée : un walkthrough synthétique vieillit mal (les skills évoluent, l'exemple dérive) alors qu'une galerie d'outputs réels jugés exemplaires reste utile dans le temps et reflète plus fidèlement ce que le marketplace produit. Le fixture initial (`examples/sample-5-room-dungeon.md`) a été supprimé.

### Contrat de stabilité v1.0.0

À partir de cette release :

- **MAJOR** sera bumpé pour : renommage de skill, suppression, changement de signature majeur du SKILL.md ou d'un agent.
- **MINOR** : ajout d'un skill ou agent, enrichissement substantiel (nouveau workflow, références ajoutées).
- **PATCH** : corrections, clarifications de doc, ajustements de trigger phrases.

Les `references/` internes des skills restent en libre évolution (ils ne font pas partie du contrat public).

## [0.9.0] — 2026-05-19

### Ajouts

- Plugin `ttrpg-editorial` (v0.5.0) : **premier agent orchestrateur** du marketplace.
  - `ttrpg-publication-director` — agent (pas skill) qui pilote un produit JDR à travers le pipeline de publication complet draft → launch en sept stages : (1) Originality Audit (`ttrpg-cliche-buster`), (2) Mechanical Validation (`stat-block-validator` + flags pour sorts/items), (3) Style Audit (`editorial-tic-auditor` + `name-revision`), (4) Table Playtest (`ttrpg-playtest-orchestrator`), (5) Holistic Editorial Review (`ttrpg-supplement-reviewer`), (6) System Conversion optionnelle (`adventure-converter`), (7) Market Readiness (`digital-product-evaluator`). Triage upfront pour décider quels stages courir selon le type de produit (scénario / bestiaire / settlement / etc.), le système cible, et l'intent commercial. Synthèse cross-stage avec identification des concerns récurrents (cliché + tic + naming overlap, mechanical + playtest overlap, etc.). Output : rapport unifié avec verdict de launch (Launch-Ready / Launch-Ready with Caveats / Conditional / Major Revision Required), launch blockers, polish prioritisé, et estimation du chemin de launch. Discipline opérationnelle : halt-on-catastrophic, parallélisation des stages indépendants (2+3), skip rules par type de produit, anti-patterns documentés (verdict inflation, findings dump, mission creep). Model : `opus` (synthèse complexe). Tools : Read, Write, Edit, Glob, Grep, Bash, Skill, TaskCreate, TaskUpdate, TaskList, TaskGet. Fichier : `plugins/ttrpg-editorial/agents/ttrpg-publication-director.md`.

### Modifications

- `ttrpg-editorial` : description et tags étendus pour refléter l'arrivée du premier agent (`agent`, `orchestration` ajoutés aux tags). Le plugin couvre maintenant 8 skills + 1 agent.
- `marketplace.json` : version bumpée à 0.9.0, description étendue au premier agent orchestrateur.
- `README.md` : décompte mis à jour (27 skills + 1 agent), nouvelle section « Agents » dans le tableau `ttrpg-editorial`, structure du repo enrichie pour montrer `agents/`, section Validation locale enrichie.
- `scripts/validate.py` : étendu pour valider aussi les fichiers `<plugin>/agents/*.md` (frontmatter YAML, name match avec nom de fichier, longueur de description, limite 1536 chars). Le script reste sans dépendances PyYAML (parseur minimaliste maison).

### Première extension de la taxonomie : skills + agents

Cette release introduit la distinction skills / agents dans le marketplace. Les **skills** sont atomiques, déclenchées par phrase-clé, exécutent une tâche précise. Les **agents** sont orchestrateurs, gèrent leur propre contexte sur plusieurs étapes, invoquent des skills à la volée. Le marketplace peut maintenant héberger les deux. Futurs agents prévus : `bestiary-builder` (multi-monstres avec cohérence cross-créature), `scenario-architect` (dialogue itératif pour designer un scénario), `campaign-prep-agent` (préparation hebdomadaire de session avec mémoire cross-sessions).

## [0.8.0] — 2026-05-19

### Ajouts

- Plugin `ttrpg-editorial` (v0.4.0) : deux nouvelles skills Tier-1 qui complètent le pipeline éditorial avec la conversion entre systèmes et l'audit mécanique pur.
  - `adventure-converter` — conversion d'aventures, scénarios et suppléments entre systèmes JDR fantasy. Quatre chemins supportés : (1) D&D 5e 2014 → 5e 2024 (mise à jour d'édition), (2) D&D 5e → Pathfinder 2e (Remastered), (3) D&D 5e → OSR (B/X, OSE, Shadowdark, old-school générique), (4) D&D 5e → narratif (notes d'adaptation PbtA/FitD). Workflow en six phases (Audit source → Matrice de conversion → Conversion mécanique → Conversion structurelle → Polish narratif → Assemblage livrable). Modes : full conversion / mechanical only / adaptation notes. Inclut cinq fichiers `references/` : `5e-2014-to-2024-deltas.md` (changements complets entre éditions : weapon mastery, nouvelles règles Hide/Search, exhaustion simplifié, refonte des classes, sorts renommés/refondus, format de stat block, vocabulaire « race » → « species »), `5e-to-pf2e-mapping.md` (architecture comparée : trois actions par tour, MAP cascade -0/-5/-10, DCs niveau-scaled, traits PF2e, succès/échec critique 10-point swing, conditions graduées, ancestry+heritage, encounter budgets Trivial→Extreme, heightening vs upcast), `5e-to-osr-translation.md` (sous-systèmes OSR détaillés : B/X / OSE / Shadowdark / Dolmenwood, HP scaling, AC ascendante vs descendante, catégories de sauvegarde classiques vs ability saves modernes, encounter philosophy avec réaction rolls et morale, treasure-as-XP, procédure de donjon avec tours et torches), `mechanical-conversion-tables.md` (tables transversales : XP par CR/niveau, treasure value, AC mapping, save DC mapping, damage scaling, monster HP scaling, spell level alignment, encounter difficulty mapping), `tone-and-structure-conversion.md` (philosophies de design par système, attentes par communauté, sidebars de conversion, règles de préservation du read-aloud, what-to-cut / what-to-add, anti-patterns de ton, template de conversion notes).
  - `stat-block-validator` — audit mécanique pur de stat blocks D&D 5e 2024. Cinq checks séquentiels : (1) conformité format MM 2024 (ordre des champs, vocabulaire, Habitat/Treasure 2024), (2) validation arithmétique (modificateur depuis score, save depuis mod+PB, attack depuis mod+PB, AC depuis armure+Dex, HP depuis HD+Con), (3) audit math CR offensive (DPR × 3 rounds) + défensive (HP × multiplier + AC), (4) audit action economy (multiattack par tier, recharge ranges, budget legendary actions, lair/regional/mythic), (5) audit vocabulaire 2024 (conditions capitalisées, action types capitalisés, recharge syntax, damage type capitalisé). Sortie : rapport de défauts structuré avec sévérité (Critical/High/Medium/Low) et stat block corrigé. Boundary explicite avec `monster-creator` (création) et `ttrpg-supplement-reviewer` (éditorial qualitatif). Inclut cinq fichiers `references/` : `stat-block-format-2024.md` (layout canonique MM 2024 avec ordre des champs, syntaxe par section, vocabulaire FR Manuel des Monstres), `cr-math-2024.md` (tables CR offensive et défensive, PB par CR, ajustements AC/attack/save, exemples chiffrés), `action-economy-audit.md` (budgets par tier, patterns standards multiattack/recharge/réaction/bonus action/legendary/lair/regional/mythic, anti-patterns), `trait-vocabulary-2024.md` (conditions officielles 2024, syntaxe save/damage/attack/targeting, vocabulaire FR complet pour conditions + damage types), `common-stat-block-errors.md` (catalogue de 24 erreurs récurrentes : arithmétique A1-A7, CR math C1-C4, action economy E1-E6, vocabulaire V1-V8, format F1-F5, avec priorité d'audit).

### Modifications

- `ttrpg-editorial` : description et tags étendus pour refléter les dimensions conversion et validation mécanique (`conversion`, `stat-block`, `validation` ajoutés aux tags). Le plugin couvre maintenant 8 skills (6 → 8).
- `marketplace.json` : version bumpée à 0.8.0, description étendue à la conversion entre systèmes et à l'audit mécanique de stat blocks.
- `README.md` : décompte mis à jour (25 → 27 skills), deux nouvelles lignes ajoutées au tableau `ttrpg-editorial`.

### Complétion du Tier-1 éditorial

Cette release ferme deux gaps Tier-1 identifiés dans l'audit du marketplace : la conversion entre systèmes (très forte valeur commerciale — la communauté JDR navigue constamment entre 5e 2014, 5e 2024, PF2e, et OSR) et la validation mécanique pure (complément indispensable à `monster-creator` pour le QA pre-publication). Le pipeline éditorial est maintenant : `ttrpg-cliche-buster` (originalité) → `monster-creator` / `magic-item-creator` / `spell-creator` (création) → `stat-block-validator` (QA mécanique) → `editorial-tic-auditor` + `name-revision` (style) → `ttrpg-playtest-orchestrator` (table) → `ttrpg-supplement-reviewer` (éditorial holistique) → `adventure-converter` (multi-système) → `digital-product-evaluator` (mise en marché).

## [0.7.0] — 2026-05-19

### Ajouts

- Plugin `ttrpg-creation` (v0.5.0) : deux nouvelles skills qui ferment l'asymétrie identifiée dans l'audit du marketplace.
  - `dungeon-creator` — création de donjons complets pour D&D 5e 2024, à l'unité, à trois échelles (5-room ~3h / small 10–15 rooms / full 16–25 rooms). Workflow en six étapes (Concept → Layout pattern → Room key → Encounter mix & faction → Pièges/trésor/secrets → Theme & GM deliverables). Cinq patterns de layout (linéaire, branching, loop, hub-and-spoke, Jaquayed avec couches verticales). Dix fonctions de salles standardisées (entrée, combat, énigme, piège, trésor, transition, social, repos, lair, rituel) avec mix ratios par échelle. Inclut cinq fichiers `references/` : `dungeon-structures.md` (patterns, 5-Room Dungeon model, layering vertical, typologie des portes/passages, conventions de carte), `room-types-and-functions-2024.md` (10 fonctions × sous-types + pitfalls + vocabulaire FR), `encounter-mix-and-pillars.md` (three-pillar framework, pacing curves, chaînes d'encounters, faction response matrix, anti-patterns), `trap-and-hazard-library.md` (4 catégories de pièges, DCs par tier, telegraphing, triade disable/bypass/suffer, catalogue de hazards, anti-patterns), `dungeon-themes-and-dressing.md` (8 thèmes archétypaux : drowned vault, necrotic crypt, fey-twisted hollow, industrial ruin, bureaucratic afterlife, living wood, infested machine, ash-and-slag forge ; sensory layering, iconography recurrence, lore seed distribution).
  - `spell-creator` — création de sorts custom pour D&D 5e 2024, à l'unité, au format PHB 2024. Couvre tous les niveaux (Cantrip → 9e), les 8 écoles, toutes les classes PHB 2024 (Bard, Cleric, Druid, Paladin, Ranger, Sorcerer, Warlock, Wizard, Artificer reprint). Workflow en six étapes (Concept → Niveau/École/Classes → Casting frame → Effet → Scaling → Assignation classe/lore/hooks). Frontière explicite avec `magic-item-creator` (effets chargés d'objets), `monster-creator` (innate spellcasting), et futures skills (class features, epic / 10e+ niveau). Inclut cinq fichiers `references/` : `spell-levels-and-tiers-2024.md` (économie de slots par niveau de personnage, benchmarks damage/condition/utility par niveau, choix du bon niveau, anti-patterns par tier), `schools-and-tradition-2024.md` (8 écoles détaillées avec conventions thématiques, mécaniques, signatures, pitfalls, anti-patterns + arbre de décision pour choisir l'école + vocabulaire FR), `casting-time-and-components-2024.md` (Action/Bonus Action/Reaction/long, syntaxe des triggers de Reaction, components V/S/M et règles de costly material, ritual rules, Concentration discipline avec anti-patterns), `spell-effect-library.md` (formes d'AoE et tailles par niveau, save vs attack rules, patterns de damage / condition / buff / debuff / summon 2024 / utility / divination / battlefield-shape), `balance-and-anti-patterns.md` (benchmarks damage par niveau, scaling math, cadence de save, discipline Concentration, catalogue d'anti-patterns : universal-anti-everything, must-have-or-die, ceiling-buster, ritual loophole, action-economy abuse, save-or-die sans staging, etc.).

### Modifications

- `ttrpg-creation` : description et tags étendus pour refléter les dimensions donjon et sort (`dungeon`, `spell` ajoutés aux tags). Le plugin couvre maintenant 11 skills (9 → 11), restant le plugin le plus dense du marketplace.
- `marketplace.json` : version bumpée à 0.7.0, description étendue aux donjons et aux sorts custom.
- `README.md` : décompte mis à jour (23 → 25 skills), deux nouvelles lignes ajoutées au tableau `ttrpg-creation`.

### Fermeture de la symétrie de création

Cette release ferme deux asymétries identifiées dans l'audit du marketplace : `settlement-toolkit-creator` couvrait les habitations sans `dungeon-creator` pour les sites de confrontation, et `magic-item-creator` couvrait le matériel sans `spell-creator` pour les options de caster. Le plugin `ttrpg-creation` couvre maintenant symétriquement personnages (PNJ / backgrounds), organisations (factions), lieux (settlements / dungeons), créatures (monstres), équipement (magic items), magie (sorts), scènes (encounters / read-aloud) et chaînes (scénarios).

## [0.6.0] — 2026-05-18

### Ajouts

- Plugin `ttrpg-creation` (v0.4.0) : nouvelle skill `encounter-builder` — construction d'encounters table-ready pour D&D 5e 2024, à l'unité, couvrant les 5 types officiels (Combat, Social, Exploration, Chase, Downtime). Workflow en cinq étapes (Setup → Calibrage → Terrain → Objectifs → Livrables table). Calibrage adaptatif par type : XP budget pour combat, attitude ladder + DCs pour social, multi-path pour exploration, lead distance + complications pour chase, time/gold + side effects pour downtime. Frontière explicite avec `scenario-writer` (chaîne narrative) et `monster-creator` (tactiques runtime). Inclut six fichiers `references/` : `encounter-types-2024.md` (5 types détaillés avec pitfalls et arbre de décision), `xp-budget-and-difficulty-2024.md` (table maître Low/Moderate/High XP × niveau, multipliers multi-monstres, daily budget, party composition adjustments), `terrain-and-objectives-library.md` (patterns terrain : cover/élévation/hazards/POI ; 8 patterns d'objectifs alternatifs au TPK ; 5 layouts archétypaux), `social-and-exploration-protocols.md` (attitude ladder, persuasion DCs, information graph, multi-path exploration, environmental hazards), `chase-and-downtime-protocols.md` (anatomie de chase, complications par terrain, exhaustion ; catalogue downtime, world reaction, side effects), `read-aloud-protocols.md` (templates par type d'encounter + résolution branches, sensory ladders, pacing, pitfalls, hand-off vers `read-aloud-crafter`).

### Modifications

- `ttrpg-creation` : description et tags étendus pour refléter la dimension encounter (`encounter`, `combat` ajoutés aux tags). Le plugin couvre maintenant 9 skills (8 → 9), devenant le plugin le plus dense du marketplace.
- `marketplace.json` : version bumpée à 0.6.0, description étendue aux encounters.

### Complétion des trous Tier 1

Cette release ferme les **4 trous Tier 1** identifiés lors de l'audit initial du marketplace : `digital-product-evaluator` (mise en marché), `monster-creator` (créatures), `magic-item-creator` (objets magiques), `encounter-builder` (encounters). Le pipeline création → audit → playtest → publication est maintenant complet.

## [0.5.0] — 2026-05-18

### Ajouts

- Plugin `ttrpg-creation` (v0.3.0) : nouvelle skill `magic-item-creator` — création d'objets magiques custom pour D&D 5e 2024, à l'unité, au format DMG. Couvre les 8 catégories standards (Armor, Weapons, Potions, Rings, Rods, Scrolls, Staves, Wands, Wondrous Items) aux 5 raretés (Common, Uncommon, Rare, Very Rare, Legendary). Workflow en six étapes (Concept → Catégorie/Frame → Mécanique → Propriétés → Lore/Origine → Variantes/Plot hooks). Calibrage par rareté. Hors-scope explicite : artefacts uniques, items sentients complets, items maudits complets (à venir comme skills dédiées). Inclut cinq fichiers `references/` : `rarity-and-attunement-guide.md` (5 raretés × power level × prix × cadence par tier de campagne ; règles d'attunement et de slots), `item-categories-2024.md` (les 8 catégories détaillées : conventions, sous-types, naming patterns, balance considerations, pitfalls, vocabulaire FR), `property-library.md` (bibliothèque de patterns récurrents : bonus statiques, triggers conditionnels, charges, daily uses, spell-like abilities, résistances, sens, mouvement, action economy, communication), `balance-and-power-budgets.md` (système informel de power budgets par rareté, tiering par niveau, synergies/anti-synergies, identity test, 6 anti-patterns à éviter), `lore-and-hook-templates.md` (11 catégories de Maker, 7 Journey Patterns, 8 Current State options, 5 Cultural Significance Tiers, 5 catégories de Plot Hooks avec exemples).

### Modifications

- `ttrpg-creation` : description et tags étendus pour refléter la dimension objets magiques (`magic-item`, `treasure` ajoutés aux tags).
- `marketplace.json` : version bumpée à 0.5.0, description étendue aux objets magiques.

## [0.4.0] — 2026-05-18

### Ajouts

- Plugin `ttrpg-creation` (v0.2.0) : nouvelle skill `monster-creator` — création de monstres complets pour D&D 5e 2024, à l'unité, au format Monster Manual. Workflow en six étapes (Concept → Stat block → Lair actions/regional effects/variants → Lore/écologie → Tactiques GM → Plot hooks). Frontière explicite avec `npc-creator` (humanoïdes nommés narratifs restent sur npc-creator ; créatures avec écologie passent ici). Calibrage par tier (CR 0–4 / 5–10 / 11–17 / 18–20 / 21+) et par rôle de combat. Inclut cinq fichiers `references/` : `cr-design-protocol-2024.md` (table maître CR×stats, offensive/defensive CR, leviers d'ajustement, calibrations par CR), `creature-types-and-tags-2024.md` (14 types officiels, tags, langues, sens, vocabulaire FR), `combat-roles.md` (8 rôles tactiques : Skirmisher, Brute, Artillery, Lurker, Soldier, Controller, Leader, Spoiler, avec stat distributions et exemples), `trait-and-action-library.md` (bibliothèque de traits, multiattack patterns, recharge abilities, réactions, legendary/lair/mythic actions), `lore-templates.md` (11 templates écologiques : apex predator, ambush hunter, swarm, scavenger, parasite, sentient collective, undead echo, fiendish bargain, fey trickster, elemental embodiment, planar exile).

### Modifications

- `ttrpg-creation` : description et tags étendus pour refléter la dimension création de monstres (`monster`, `bestiary` ajoutés aux tags).
- `marketplace.json` : version bumpée à 0.4.0, description étendue aux monstres.

## [0.3.0] — 2026-05-18

### Ajouts

- Plugin `ttrpg-editorial` (v0.3.0) : nouvelle skill `digital-product-evaluator` — évaluation commerciale d'un produit JDR sur DriveThruRPG selon quatre axes (Listing copy, Pricing strategy, Visuels, Positionnement). Deux modes (pre-launch et post-launch) avec scorecard verdict (Strong / Adequate / Needs Work / Blocking Issue) et plan d'action priorisé par ROI. Comble la référence en hand-off déclarée par `ttrpg-supplement-reviewer` et `ttrpg-playtest-orchestrator`. Inclut cinq fichiers `references/` : `drivethrurpg-anatomy.md` (taxonomies, badges, POD, NSFW gating), `pricing-benchmarks.md` (benchmarks prix × pages × type, PWYW vs fixed, calendrier promos), `listing-copy-patterns.md` (formules de titres, structures de blurbs, tag-stacking, exemples avant/après), `visual-evaluation-protocol.md` (test thumbnail, typographie cover, preview pages, gallery), `positioning-templates.md` (USP, paysage concurrentiel, personas, audience-channel fit, alignement marque).

### Modifications

- `ttrpg-editorial` : description et tags étendus pour refléter la dimension mise en marché (`drivethrurpg`, `pricing` ajoutés aux tags).
- `marketplace.json` : version bumpée à 0.3.0, description étendue à la mise en marché.

## [0.2.0] — 2026-05-17

### Ajouts

- Plugin `ttrpg-editorial` (v0.2.0) : nouvelle skill `ttrpg-playtest-orchestrator` — playtest multi-passes (audit mécanique, simulation de partie avec cinq personas, retours en voix, synthèse cross-référencée) pour D&D 5e 2024/2014, OSR, PbtA, FitD et systèmes narratifs génériques. Inclut un orchestrateur Python (`scripts/playtest_orchestrator.py`) en dry-run par défaut.

### Modifications

- `ttrpg-editorial` : description et tags étendus pour refléter la dimension playtest (`playtest` ajouté aux tags).

## [0.1.0] — 2026-05-04

### Ajouts

- Création initiale du marketplace `ludomancien-skills`.
- Plugin `ttrpg-creation` (v0.1.0) : `npc-creator`, `faction-creator`, `scenario-writer`, `settlement-toolkit-creator`, `backgrounds`, `read-aloud-crafter`.
- Plugin `ttrpg-editorial` (v0.1.0) : `ttrpg-supplement-reviewer`, `ttrpg-cliche-buster`, `name-revision`, `editorial-tic-auditor`.
- Plugin `ttrpg-tables` (v0.1.0) : `urban-d100-encounters`, `random-encounter-creator`.
- Plugin `ttrpg-print` (v0.1.0) : `ttrpg-print-design`, `midjourney-prompt-generator`, `midjourney-prompt-auditor`, `tarot-card-portrait`.
- Plugin `jdr-fr` (v0.1.0) : `mots-rares-jdr`, `fanzine-advice`.
- Script de validation `scripts/validate.py`.
