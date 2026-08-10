---
skill: <nom-du-skill-ou-agent>
plugin: <ttrpg-creation | ttrpg-editorial | ttrpg-tables | ttrpg-print | jdr-fr>
plugin-version: <version du plugin au moment de la génération — voir plugins/<plugin>/.claude-plugin/plugin.json>
date: YYYY-MM-DD
prompt: |
  <le prompt ou la demande qui a généré ce contenu, tel que formulé à Claude>
why: |
  <1-3 phrases : pourquoi cet output mérite d'être préservé. Sois précis —
  qu'est-ce qui est exemplaire ? le ton, la structure, un cas limite bien
  géré, une synthèse cross-stage, une voix particulière, etc.>
tags: [tag1, tag2]
edited: false
---

# <Titre du contenu>

<L'output du skill ou de l'agent, collé tel quel. Pas de retouche.

Si tu as dû éditer ne serait-ce qu'un peu, passe `edited` à `true` dans le
frontmatter ci-dessus et ajoute une ligne `edits:` qui décrit brièvement
ce que tu as changé (« corrigé typo », « renommé un PNJ », etc.).>
