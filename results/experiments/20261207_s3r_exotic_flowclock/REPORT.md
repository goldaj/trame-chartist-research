# H1-268 FLOWCLOCK — le prix lu au rythme des échanges

[Protocole](../../../research/s3r_exotic/PROTOCOL_268_FLOWCLOCK.md) · [Code](../../../research/s3r_exotic/flowclock_h1_268.py) · [Métriques](metrics.json)

Sur 32 heures terminées, la clôture où le volume franchit chacun des sept octiles donne un point de lecture, comparé à la droite joignant les extrémités. Aucun prix intrabar extrapolé. 43 800 origines Bitstamp H1 2017–21 ; 43 056 ajustées.

| Variante | Exactitude équilibrée | Brier | Décisions changées |
|---|---:|---:|---:|
| CUT22 | 55,714 % | 0,245642 | 0 |
| Horloge de volume | 55,529 % | 0,245422 | 1 831 |
| Temps ordinaire | 55,705 % | 0,245473 | 1 958 |
| Volumes tournés | 55,673 % | 0,245498 | 1 730 |

Le Brier baisse de 0,089 % en relatif contre CUT, mais l'exactitude baisse de −0,185 point (95 % apparié [−0,356 ; −0,007] point) et les deux témoins font mieux en décision. Pas de changement de référence. 4,182 % du poids équilibré changé ; insuffisant pour combler 4,286 points même avec correction parfaite de ces décisions.

Fixtures volume uniforme et concentré, unité, futur, trou et volume nul. Deux replays exacts ; aucune réserve ni PnL. Rejouer avec données épinglées, CUT54 et `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_exotic.flowclock_h1_268 --out exotic268`.
