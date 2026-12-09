# H1-819 · REACHWORD : fermer quand tous les états deviennent mutuellement accessibles

Chaque bougie close non plate combine sens du corps et volume haut/bas, défini à partir de l’heure précédente. Les passages entre symboles ajoutent des arêtes au graphe. On ferme lorsque les quatre symboles peuvent chacun atteindre les trois autres par les transitions déjà vues. Ce n'est pas simplement avoir vu les quatre. En minute, la réciprocité ferme en médiane à **13 min** contre **10 min** pour la simple présence ; en 5 min, elle ferme à **45 min**, sur bien moins d’heures.

| Même MONITOR, 43 800 origines | Heures avec coupe | Direction H+1 équilibrée, TRAIN long |
|---|---:|---:|
| CUT | — | 55,714 % |
| Graphe minute | 95,93 % | 55,663 % |
| Types vus, sans graphe | 96,26 % | 55,627 % |
| Graphe minute, volume retardé | 98,45 % | 55,696 % |
| Graphe en 5 min | 52,60 % | 55,710 % |

Le graphe minute ajuste 266 décisions, mais reste **−0,051 point** sous CUT (IC apparié mensuel [−0,115 ; +0,013]). Avec 34 733 h de TRAIN au lieu de 17 416, il atteint 55,663 % contre 55,654 %, soit **+0,009 point** (IC [−0,097 ; +0,118]). Le léger mieux contre le témoin « types vus » ne se retrouve pas contre les autres bras et ne constitue pas un gain prédictif.

[Protocole avant exécution](PROTOCOL.md), [code](../../../research/token_grammar/reachword_h1_819.py), [agrégats](metrics.json). Fixtures et comparaison exhaustive de 4 096 trajectoires synthétiques, deux répliques identiques des métriques et sorties privées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/reachword_h1_819.py exotic819/a`. Or prévu sur support minute vérifié après cotation, réserve 2022–26 fermée, aucun ordre.
