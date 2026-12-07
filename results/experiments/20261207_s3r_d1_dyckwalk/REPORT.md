# D1-188 DYCKWALK — la grammaire des retours à zéro

[Protocole](../../../research/s3r_d1/PROTOCOL_188_DYCKWALK.md) · [Code](../../../research/s3r_d1/dyckwalk_d1_188.py) · [Métriques](metrics.json)

Chaque heure vaut +1, 0 ou −1. En comptant les excursions fermées de ce chemin de signes et son dernier morceau ouvert, le token décrit la syntaxe des retours à l'équilibre. Même TWIN, même cible et même cohorte de 1 826 dates UTC Bitstamp 2017–21.

| Variante | Exactitude équilibrée | Brier | Décisions changées |
|---|---:|---:|---:|
| TWIN | 54,52 % | 0,247736 | 0 |
| DYCKWALK | 53,37 % | 0,247662 | 168 |
| Grammaire après rotation des signes | 53,80 % | 0,247365 | 209 |
| Sommes des signes par blocs | 52,76 % | 0,247802 | 205 |

Écart −1,15 point contre TWIN, intervalle 95 % apparié [−2,48 ; +0,14] points ; aucune année gagnée. L'ordre tourné est meilleur dans les deux métriques ; le léger Brier brut de l'original n'établit pas l'utilité. La grammaire touche 9,14 % du poids équilibré et ne peut atteindre 70 % par ces changements seuls. Ne pas élargir.

Tests boucles ouvertes, plates et miroir, invariance d'unité/futur et détection de lacune. Deux replays strictement identiques, métriques et prédictions privées. Aucune réserve ni PnL. Rejouer avec données épinglées, TWIN38 et `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_d1.dyckwalk_d1_188 --out daily188`.
