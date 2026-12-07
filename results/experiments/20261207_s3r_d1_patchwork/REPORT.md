# D1-195 PATCHWORK — six lectures dans un seul token quotidien

[Protocole](../../../research/s3r_d1/PROTOCOL_195_PATCHWORK.md) · [Code](../../../research/s3r_d1/patchwork_d1_195.py) · [Métriques](metrics.json)

Regrouper des dimensions de six familles (formes miroir, distribution du volume par prix, symétrie intrajournalière, sous-suites monotones, boucles de signes et accents). Même ridge/TWIN, aucune sélection sur score lors de la composition. 1 826 dates UTC Bitstamp 2017–21 ; mêmes données BTC, dimensions non synonymes mais pas de nouvelles observations indépendantes.

| Variante | Champs ajoutés | Exactitude équilibrée | Brier | Décisions changées |
|---|---:|---:|---:|---:|
| TWIN | 0 | 54,52 % | 0,247736 | 0 |
| Contexte compact | 12 | 52,51 % | 0,248101 | 305 |
| Compact dupliqué, même échelle | 36 | 52,51 % | 0,248101 | 305 |
| Contexte diversifié | 36 | 50,13 % | 0,249617 | 493 |

Écart riche contre TWIN −4,39 points, intervalle 95 % apparié [−7,11 ; −1,85] points, zéro année gagnée sur cinq. Écart riche contre compact −2,38 points brut, intervalle [−4,99 ; +0,18] points. La diversité des champs change 26,88 % du poids équilibré mais ne corrige pas utilement la direction. Le duplicata est numériquement équivalent au compact à 1e-12 et ne change aucune de ses décisions. Cela réfute ce regroupement et ce décodeur sur ce lot, pas l'idée de tokens riches en général.

Tests des six composants, dépendances épinglées, invariance du futur, même TWIN, deux replays exacts. Aucune réserve ni PnL. Rejouer avec données épinglées, TWIN38 : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_d1.patchwork_d1_195 --out daily195`.
