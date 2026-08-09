---
name: mots-rares-jdr
description: Génère des articles de mots rares français pour le glossaire jeuxderole.org. Utiliser quand l'utilisateur demande de créer un article de mot rare, un mot littéraire/archaïque pour le JDR, ou du contenu pour jeuxderole.org/mots-rares. Produit une définition étymologique, des inspirations ludiques par genre (médiéval-fantastique, SF, horreur/gothique, contemporain), des mécaniques de table, et des pistes d'approfondissement.
---

# Générateur d'articles — Mots rares pour le JDR

Génère des articles pour la section "Mots rares" du glossaire jeuxderole.org. Ces articles présentent des mots français littéraires, archaïques ou savants avec des applications concrètes en jeu de rôle.

## Format de sortie

Produire du Markdown structuré prêt à intégrer dans le CMS du site.

### Structure obligatoire

```markdown
# Mot rare : *[Mot]*

**Accroche** : *« [Citation évocatrice, poétique, ~10 mots] »*

---

## Définition

* **Sens principal** : [Définition concise et précise]
* **Étymologie** : [Origine grecque/latine/autre + composition]
* **Nuances** : [Registre, connotations, synonymes proches]

---

## Inspirations ludiques

### 1. Médiéval-fantastique

* **Artefact / Lieu / Créature** : [Exemple concret utilisant le mot]
* **Accroches rapides** :
  + Nom d'artefact/lieu : *[Nom évocateur]*
  + Pouvoir ou effet : *[Description mécanique/narrative]*
  + Intrigue liée : *[Amorce de scénario en une phrase]*

### 2. Science-fiction

* **Technologie / Monde / IA** : [Exemple concret]
* Exemple : *[Phrase d'ambiance ou description]*

### 3. Horreur / Gothique

* **Atmosphère / Rituel / Malédiction** : [Exemple concret]
* Exemple : *[Phrase d'ambiance]*

### 4. Contemporain / Post-apo / Autres genres

* **Usage narratif** : [Exemple concret]
* Exemple : *[Phrase d'ambiance]*

---

## À la table

* **Mini-mécanique** : [Règle simple, bonus/malus, jet spécial]
* **Question aux joueurs** : *« [Question ouverte pour engagement] »*
* **Mini-intrigue en 2 phrases** : *[Amorce de quête utilisant le mot]*

---

## Pour aller plus loin

* **Mots associés** : *[3-4 mots thématiquement liés]*
* **Référence** : [Source historique, littéraire ou culturelle]
* **Invitation** : *« [Question ouverte au lecteur] »*
```

## Directives de rédaction

### Ton et style
- Registre : cultivé mais accessible, jamais pédant
- Accroches : poétiques, évocatrices, mémorables
- Inspirations : concrètes et immédiatement utilisables en partie

### Sélection des mots
Privilégier les mots qui sont :
- Rares mais prononçables (éviter l'obscurité gratuite)
- Évocateurs visuellement ou phonétiquement
- Polyvalents (applicables à plusieurs genres)
- Français authentiques (pas de néologismes)

### Qualité des inspirations
Chaque inspiration doit :
- Être spécifique au genre concerné
- Proposer quelque chose d'actionnable (nom, lieu, mécanisme)
- Stimuler l'imagination sans imposer

### Mini-mécaniques
- Simples et génériques (compatibles D&D 5e, PbtA, etc.)
- Bonus/malus conditionnels ou jets spéciaux
- Éviter les mécaniques trop complexes

## Exemple complet

Voir `references/exemple-selenien.md` pour un article de référence.

## Métadonnées pour le CMS

L'article doit pouvoir générer ces métadonnées :
- **Titre** : Le mot
- **Description courte** : La définition (sens principal)
- **Tags** : `rare`, `mots-rares`
- **Date** : Date de génération

### Bloc SEO (obligatoire)

En plus des métadonnées CMS ci-dessus, produire systématiquement ce bloc pour le référencement de jeuxderole.org :

```markdown
## SEO

* **Slug** : `mots-rares/[mot-en-minuscules-sans-accents]`
* **Meta description** (~155 caractères) : [Phrase accrocheuse reprenant le mot, son sens et son usage JDR — optimisée pour l'affichage dans les résultats de recherche]
* **Title (balise <title>)** : [Mot] — mot rare pour le JDR | jeuxderole.org
* **Tags** : `rare`, `mots-rares`, + tag(s) de genre parmi `méd-fan`, `SF`, `horreur`, `contemporain` (selon les inspirations les plus fortes de l'article — au moins 1, jusqu'à 3)
* **Liens internes suggérés** (2-3) : [Titres d'articles existants du glossaire vers lesquels pointer, avec justification d'une ligne pour chaque — thème partagé, genre partagé, ou mot associé]
```

**Avant de produire le bloc SEO**, la liste des articles déjà publiés dans le glossaire doit déjà avoir été obtenue à l'étape 1bis ci-dessous — c'est elle qui sert à choisir 2-3 liens internes pertinents plutôt que des titres inventés. Si cette liste n'a pas pu être obtenue malgré la demande, produire le bloc SEO sans la section liens internes et l'indiquer explicitement (« Liens internes : à compléter — liste des articles existants non fournie »).

## Processus de génération

1. Vérifier que le mot est authentiquement français et rare

### 1bis. Vérification de doublon (étape bloquante, avant rédaction)

Avant d'écrire la moindre ligne de l'article, demander à l'utilisateur la liste des articles déjà publiés dans le glossaire (titres et mots couverts), si elle n'a pas déjà été fournie.

- **Dédupliquer** : si le mot proposé a déjà son propre article, le signaler immédiatement à l'utilisateur et suspendre la rédaction — proposer un mot alternatif ou attendre une confirmation explicite avant de produire un second article sur le même mot.
- **Conserver la liste** pour l'étape 7 (bloc SEO) : elle sert à choisir 2-3 liens internes pertinents plutôt que des titres inventés.
- Si l'utilisateur ne fournit pas cette liste malgré la demande, le signaler et continuer sans elle : le bloc SEO final n'aura alors pas de liens internes vérifiés.

### 2. Vérification étymologique (étape bloquante)

Avant de rédiger l'article, confirmer que le mot figure dans un dictionnaire de référence reconnu (CNRTL/TLFi, ou Littré). Cette étape est **bloquante** : on ne passe pas à la rédaction sans elle.

- Si l'étymologie est attestée avec certitude par la source consultée, la présenter normalement (« Du grec *Selênê*... »).
- Si l'étymologie est incertaine, contestée, ou reconstituée par analogie (aucune source ne la confirme fermement), elle doit être formulée avec prudence — « probablement de... », « d'origine incertaine, rapprochée de... », « étymologie discutée » — et ce flag doit être signalé explicitement à l'utilisateur dans la réponse (pas seulement dans l'article).
- **Ne jamais publier une étymologie non sourcée comme un fait établi.** Un modèle de langage hallucine avec le plus de confiance précisément sur ce type de détail érudit ; jeuxderole.org publie ces articles tels quels, une étymologie fabriquée présentée comme certaine est une faute de crédibilité irréversible pour le site.
- Si le mot lui-même ne peut pas être confirmé comme authentiquement français dans une source de référence, ne pas produire l'article : le signaler à l'utilisateur et proposer un mot alternatif ou demander confirmation.

3. Créer une accroche poétique originale
4. Développer 4 inspirations variées par genre
5. Concevoir une mini-mécanique élégante
6. Proposer des mots associés thématiquement cohérents
7. Produire le bloc SEO (voir section « Bloc SEO » ci-dessus) — utiliser la liste des articles existants obtenue à l'étape 1bis pour les liens internes
