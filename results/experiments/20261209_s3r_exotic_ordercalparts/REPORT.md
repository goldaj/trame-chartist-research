# H1-746 · ORDERCALPARTS — le niveau améliore le Brier, pas le rang de la figure

| Lecture | Précision équilibrée H+1 | Brier |
|---|---:|---:|
| CUT | 55,714 % | 0,245642 |
| Correction monotone complète de H1-743 | 55,687 % | 0,245466 |
| Niveau seul, identique pour tout le mois | 55,581 % | 0,245418 |
| Forme centrée seule | 55,618 % | 0,245689 |

Sur 43 800 origines, le gain Brier descriptif de la correction complète est 0,00017645 ; le niveau seul gagne **0,00022369**, la forme seule perd 0,00004733, et l'interaction comptable vaut +0,00000008. Le morceau que l'on aurait attribué au « bon rang » ne produit donc pas ce gain de Brier. Aucun bras ne dépasse CUT en direction. Cette décomposition n'est ni une preuve de causalité ni un test indépendant du pilote qui a motivé l'audit.

La moyenne qui recentre la forme utilise exclusivement le résidu TRAIN de chaque pli. Aucun bornage n'a joué. La prédiction d'origine H1-743, son seuil, les dates, classes, repli et masque sont reconnus bit à bit ; les deux nouveaux replays le sont aussi. [Protocole](PROTOCOL.md), [mesures](metrics.json), [outil](../../../research/token_grammar/ordercalparts_h1_746.py). Aucun accès à la réserve. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/ordercalparts_h1_746.py exotic746/a`.
