# H1-939 · SOLOQUANT : retrouvailles après deux solos
Deux voix (signe du corps et déséquilibre des mèches) déclenchent un battement lorsqu'elles changent de signe d’une bougie à l’autre. Ce découpage ne ferme qu’à une inversion simultanée, après le même nombre non nul d’inversions solo pour chaque voix depuis la précédente inversion simultanée. Le mécanisme se distingue de RHYTHMFORK, qui énumère des périodes compatibles.

| Variante | Précision équilibrée sur 43 800 origines |
|---|---:|
| CUT | 55,714 % |
| SOLOQUANT, TRAIN 2013–16 | 55,699 % |
| SOLOQUANT, TRAIN 2015–16 (secondaire) | 55,666 % |
| Mêmes frontières sans contenu (long) | 55,695 % |
| Premier simultané sans critère (long) | 55,687 % |
| Mèches décalées d’une heure (long) | 55,624 % |

Le candidat ferme **26,04 %** des fenêtres (11 407), à 8 h médianes contre 4 h pour le simultané simple. 105 décisions changent : 49 corrections et 56 dégradations. **−0,015 point** par rapport à CUT, intervalle apparié par mois **[−0,065 ; +0,033]**. Brier 0,245638 contre 0,245642 ; aucun gain établi et aucune raison de promouvoir ce découpage. Les deux comptes sont identiques par construction pour les émissions du candidat, donc ils ne constituent pas deux dimensions indépendantes.

[Protocole](PROTOCOL.md) · [Agrégats et empreintes](metrics.json) · [Code](../../../research/token_grammar/soloquant_h1_939.py). Deux exécutions déterministes, fixtures validées, aucun prix ou fichier par cas publié. Reproduction : un fil BLAS, depuis le dépôt préparé, `PYTHONPATH=. timeout 60 python research/token_grammar/soloquant_h1_939.py out/soloquant`. Entrées, repli et débit identiques à H1-938. MONITOR exploratoire 2017–21 ; réserve 2022–26 fermée.
