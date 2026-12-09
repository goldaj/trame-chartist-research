# H1-882 · CYCLEBALLOT

Trois actes sont comparés sur le corps absolu, la mèche haute et la mèche basse : ces trois votes peuvent donner A>B, B>C et C>A. La première boucle en M1 ferme **6 921 heures sur 43 800 (15,8 %)**. Le modèle change 158 décisions et donne **55,688 %**, contre **CUT 55,714 %**, soit −0,026 point (IC blocs mois [−0,088 ; +0,038]).

| Coupe | Émissions | Médiane après début | Direction, TRAIN long |
|---|---:|---:|---:|
| Cycle de majorité M1 | 6 921 | 24 min | 55,688 % |
| Trois classements distincts sans cycle | 33 301 | 22 min | 55,642 % |
| Cycle, mèches du troisième acte échangées | 6 955 | 24 min | 55,600 % |
| Cycle M5 | 3 577 | 30 min | 55,713 % |
| CUT | — | — | 55,714 % |

La permutation des mèches conserve presque le même nombre de coupes, pas les mêmes décisions. Le contraste reste insuffisant pour attribuer un gain au vote circulaire. En M5, chaque acte ne contient que deux bougies au maximum, donc sa fermeture ne peut arriver qu’à la fin du troisième acte : ce n’est pas une graduation de temps équivalente à M1. En TRAIN long, 1 214 clauses M1 contre 575 en TRAIN court, mais le score est au niveau de la version courte (55,695 %). Brier 0,245648 contre 0,245642 ; pas de gain établi.

[Protocole](PROTOCOL.md) prépublié (`5e08e8a128f198154df6ec6f1c5a53b6f516cfcc`), [code et fixtures](../../../research/token_grammar/cycleballot_h1_882.py), [agrégats et empreintes d’entrée](metrics.json). Deux répliques identiques des agrégats (`f4ee74ed6c204855cd3a630216b766645a325dbcb179cc6dd3670e3f93759a3a`) et des sorties privées (`d13ee226c97c1962db4b88c02adc00fa2aedce08a1aa54d06df43813a6ee1790`). Commande à partir des entrées épinglées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.cycleballot_h1_882 SORTIE`. Réserve 2022–26 fermée ; aucun ordre, aucun prix brut ni prédiction individuelle publié.
