# H1-720 PORTFOLIOBUDGET : le meilleur classement interne en log-loss ne se traduit pas en direction
Les corps et mèches ternaires seuls sont sélectionnés avant lecture de MONITOR, avec ou sans les pénalités. Log-loss interne 0,69663, rangs 0,71122. Fit des bras gelé sur 43 811 cibles passées, fin 31 décembre 2016 à 03 h UTC (embargo strict de 20h).
| Bras, 43 800 origines 2017–21 | Exactitude équilibrée | Brier |
|---|---:|---:|
| Choix gelé (corps/mèches) | 50,178 % | 0,250997 |
| Moyenne des quatre bras gelés | 54,011 % | 0,250615 |
| Rangs gelés | 54,967 % | 0,249944 |
| Choix uniforme parmi les quatre singletons (moyenne des scores) | 52,261 % | — |
| CUT | 55,714 % | 0,245642 |

Choix vs moyenne : −3,833 points, IC 95 % apparié [−4,449 ; −3,241]. Choix vs CUT : −5,536 points [−6,260 ; −4,832]. Ce test révèle le risque de choisir une grammaire sur une métrique différente de l'objectif directionnel ; il ne départage pas l'effet du critère, du changement temporel ou du décodeur gelé. Les rangs restent un témoin, pas une resélection après lecture. La pénalité n'a changé aucune décision.

[Protocole avant calcul](PROTOCOL.md) · [Code](../../../research/token_grammar/portfoliobudget_h1.py) · [Sélection faite avant calcul du score MONITOR](selection.json) · [Métriques](metrics.json). Une première tentative a échoué avant score à cause du nom de la variable CUT ; correction mécanique sans changer le protocole. Deux replays exacts (1,24 s et 1,02 s), y compris l'archive privée. `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/portfoliobudget_h1.py OUT`. Aucun prix ou vecteur par date publié, réserve 2022–26 fermée.
