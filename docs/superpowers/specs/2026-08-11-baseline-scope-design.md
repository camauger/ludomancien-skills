# Portée de la baseline 5e-2024 et garde anti-contradiction — Design

**Date** : 2026-08-11
**Origine** : suivi n°3 de la revue globale de branche du 2026-08-10 (remédiation `docs/revue-designer-2026-08-07.md`), parqué comme « systémique, plus difficile à faire plus tard ».

---

## Problème

Deux fichiers définissent la structure du stat block MM 2024, dans deux plugins différents, et ils se contredisent.

- `plugins/ttrpg-creation/references/5e-2024-baseline.md` (251 lignes, niveau plugin) — conditions, types de dégâts, patterns de recharge, table CR → XP → PB, layout MM 2024 (§5), deltas 2024 (§6). Consommée par 12 fichiers, **tous dans `ttrpg-creation`**. Sa §6 énonce que le Monster Manual 2024 a supprimé les lair actions et les effets régionaux, qui ne survivent qu'en Legacy opt-in.
- `plugins/ttrpg-editorial/skills/stat-block-validator/references/stat-block-format-2024.md` (708 lignes, dans le skill) — Field Order, syntaxe de champ, gabarits de traits et d'actions, vocabulaire FR, self-test.

Trois contradictions actives en découlent :

1. **Lair / regional / mythic.** `stat-block-validator/SKILL.md:121` les liste en « Standard sub-headers » et `references/action-economy-audit.md` les attend par tier (« Standard for major bosses » au tier 4). La baseline et `monster-creator` (corrigé en P0) les traitent en Legacy opt-in. **Conséquence concrète : le validateur du marketplace signalerait comme défectueuse la sortie correcte de son propre générateur.**
2. **Habitat / Treasure.** Le Field Order du validateur les liste comme champs inline du stat block. La baseline §5 ne les contient pas, et `monster-creator` les traite en prose narrative sous « Lore and Ecology ».
3. **Duplication structurelle.** Le Field Order (~65 lignes) redéfinit ce que la baseline §5 définit déjà (82 lignes). C'est la source des deux contradictions ci-dessus, et de celles à venir.

La cause racine est de portée : la baseline a été créée en P1 comme source de vérité, mais cantonnée à `ttrpg-creation`. Le skill qui en a le plus besoin vit dans un autre plugin et maintient donc sa propre version.

## Décisions cadrantes

**Le scénario visé est la dérive interne, pas l'installation partielle.** Le marketplace est utilisé en entier ; une référence traversant la frontière de plugin est acceptable. (Décision utilisateur.)

**La baseline fait autorité sur le layout.** Le validateur renonce à sa définition concurrente et pointe vers elle. Cohérent avec P0, où le layout canonique a été établi depuis `monster-creator`. (Décision utilisateur.)

**Les références inter-plugins sont déjà supportées.** Vérifié : `check_referenced_files` (`scripts/validate.py`) résout le chemin complet par `normpath` contre le dossier du skill. Depuis `plugins/ttrpg-editorial/skills/stat-block-validator/`, le chemin `../../../ttrpg-creation/references/5e-2024-baseline.md` atterrit correctement dans `plugins/ttrpg-creation/references/` et sera validé. **Aucun changement d'outillage n'est requis pour le pointeur.**

## Architecture

### Frontière d'autorité

| Contenu | Propriétaire | Motif |
|---|---|---|
| Conditions, types de dégâts, recharge, table CR → XP → PB, deltas 2024 | `5e-2024-baseline.md` | déjà le cas, inchangé |
| Layout du stat block (ordre et présence des champs) | `5e-2024-baseline.md` §5 | décision utilisateur ; le validateur y renvoie |
| Syntaxe de champ fine, gabarits de traits et d'actions, tolérances, cas limites | `stat-block-format-2024.md` | métier propre du validateur, absent de la baseline |
| Vocabulaire FR (Manuel des Monstres), self-test | `stat-block-format-2024.md` | idem |

Le validateur cesse d'être une seconde définition du format et redevient la procédure de vérification *de* ce format.

### Composants

**1. Pointeur** — `stat-block-format-2024.md` remplace sa section « Field Order (Required) » par un renvoi vers `../../../ttrpg-creation/references/5e-2024-baseline.md` §5, avec une phrase explicite : la baseline fait autorité sur l'ordre et la présence des champs ; ce fichier ne couvre que la syntaxe interne de chaque champ.

**2. Corrections de contradiction** — trois fichiers du validateur :
- `SKILL.md:121` : lair / regional / mythic passent de « Standard sub-headers » à Legacy opt-in, avec renvoi à la baseline §6.
- `references/action-economy-audit.md` : les tables par tier cessent d'attendre des lair actions ; leur absence n'est plus un défaut. Les lignes concernées deviennent « Legacy, opt-in — absence attendue en 2024 ».
- `references/stat-block-format-2024.md` : les sections dédiées Lair Actions, Regional Effects et Mythic Actions prennent l'étiquette Legacy (elles restent, car le validateur doit savoir valider un bloc Legacy qu'un utilisateur lui soumet).

Habitat / Treasure disparaissent des champs du stat block par la suppression du Field Order — résultat voulu, pas accidentel : il est consigné ici que la baseline §5 ne les contient pas et que `monster-creator` les traite en prose.

**3. Garde anti-contradiction** — nouveau `scripts/test_canonical_facts.py`, ramassé sans changement par la commande CI existante (`discover -s scripts`).

Une table de faits canoniques, chacun portant : identifiant, expression régulière détectant l'affirmation **contraire**, contextes où elle reste légitime, et raison. Le test parcourt tous les `.md` sous `plugins/` et échoue si un fait est contredit hors contexte autorisé.

Faits d'amorçage — les six deltas de la baseline §6, plus deux de format acquis en P0 :

| Identifiant | Affirmation contraire interdite hors Legacy |
|---|---|
| `no-surprise-round` | « surprise round » affirmé comme mécanique courante |
| `potion-bonus-action` | potion présentée comme coûtant une Action |
| `lair-regional-dropped` | lair actions / effets régionaux présentés comme standard ou requis |
| `immunities-merged` | ligne « Condition Immunities » séparée |
| `additive-budgets` | multiplicateur XP de taille de groupe |
| `three-attitudes` | échelle à cinq attitudes donnée comme RAW 2024 |
| `attack-roll-syntax` | « Melee Weapon Attack: », « to hit with spell attacks » |
| `scaling-label` | « At Higher Levels » |

**Contexte autorisé** — un hit passe dans trois cas : (a) il se trouve dans un bloc étiqueté Legacy, détecté par un marqueur (`Legacy`, `2014 pattern`, `flag as legacy`) sur la ligne ou dans les trois lignes précédentes ; (b) il est dans une règle qui *nomme* le motif pour l'interdire — le validateur doit pouvoir citer « Melee Weapon Attack: » pour le proscrire ; (c) il figure dans une liste d'emplacements légitimes connus, explicite et commentée (la table de correspondance 2014→2024, la liste des deltas elle-même).

**Synchronisation doc ↔ garde** — le test compte les puces de la baseline §6 et vérifie qu'il existe un fait gardé pour chacune. Ajouter un delta 2024 sans écrire son garde fait échouer le test.

## Erreurs et cas limites

- **Faux positifs** : discipline héritée de la tâche 24 — on resserre le motif ou on documente l'emplacement légitime ; on ne fait jamais taire un hit. Le message d'échec cite fichier, ligne et la raison du fait, pour que la correction soit évidente.
- **Valeur malformée dans la table** : la table est du code, pas de la donnée externe ; une regex invalide fait échouer l'import, ce qui est le comportement voulu.
- **Fichier illisible** : les `.md` sont lus en UTF-8 avec `errors="replace"` pour qu'un octet inattendu ne fasse pas planter la passe.
- **Coût** : le dépôt compte quelques centaines de `.md` ; un balayage par fait est de l'ordre de la seconde, acceptable en CI.

## Tests

TDD, comme les tâches 23, 24 et 26.

- **Table de faits** : pour chaque fait, un cas positif (texte contredisant → échec attendu) et un cas négatif (le même texte sous étiquette Legacy → aucun échec), sur des fichiers temporaires.
- **Contexte autorisé** : un test que le marqueur Legacy à trois lignes au-dessus autorise, et qu'à quatre lignes il n'autorise plus (borne pinée, comme la borne 5/6 mots de la tâche 23).
- **Synchronisation** : un test qui ajoute une puce fictive à une copie de la baseline §6 et vérifie que le compte échoue.
- **Dépôt réel** : le test doit passer sur l'arbre après les corrections de contradiction — c'est la preuve que les corrections sont complètes.

## Périmètre

**Inclus** : les trois fichiers du validateur, le nouveau test, et les corrections que le test réel exige.

**Exclus, suivis séparés** : le balayage d'`adventure-converter/references/` (suivi n°2) et la dépendance `anthropic` en CI (suivi n°1). Aucun déplacement de la baseline elle-même : elle reste à `plugins/ttrpg-creation/references/`, ce qui évite de réécrire les 12 renvois existants.

## Critères de réussite

1. Aucun fichier du dépôt ne présente les lair actions / effets régionaux comme du contenu 2024 standard.
2. `stat-block-format-2024.md` ne contient plus de définition de l'ordre des champs ; il pointe vers la baseline.
3. `scripts/test_canonical_facts.py` passe sur l'arbre réel, et échoue si l'on réintroduit à la main l'une des huit contradictions.
4. `python scripts/validate.py` reste à 0 erreur, avec les avertissements de fraîcheur inchangés.
5. La CI reste verte sans modification du workflow.
