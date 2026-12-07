# H1-259 NEEDLE — les excursions de part et d'autre d'une droite locale

[Protocole](../../../research/s3r_exotic/PROTOCOL_259_NEEDLE.md) · [Code](../../../research/s3r_exotic/needle_h1_259.py) · [Métriques](metrics.json)

Huit champs : excursions relatives maximales au-dessus et au-dessous de la droite joignant les extrémités, sur quatre blocs de huit heures terminées. 43 800 origines Bitstamp H1 2017–21 ; 43 056 ajustées.

| Variante | Exactitude équilibrée | Brier | Décisions changées |
|---|---:|---:|---:|
| CUT22 | 55,714 % | 0,245642 | 0 |
| Excursions maximales | 55,607 % | 0,245595 | 440 |
| Excursions moyennes | 55,684 % | 0,245623 | 155 |
| Points intérieurs tournés | 55,605 % | 0,245590 | 493 |

Écart −0,107 point contre CUT, intervalle 95 % apparié [−0,204 ; −0,014] point et 25 mois gagnés sur 59. Le gain brut en Brier ne distingue pas la variante de l'ordre tourné, meilleur en Brier. L'excursion moyenne fait mieux en décision. Pas d'élargissement : 1,004 % du poids équilibré changé et aucun avantage directionnel.

Tests droite, pic et creux, invariance d'unité/futur et rejet de lacune ; deux replays identiques pour les métriques et prédictions privées. Aucune réserve ni PnL. Rejouer avec données épinglées, CUT54 et `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_exotic.needle_h1_259 --out exotic259`.
