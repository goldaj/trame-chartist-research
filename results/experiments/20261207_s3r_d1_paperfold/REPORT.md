# D1-181 PAPERFOLD — replier une journée sur midi

[Protocole](../../../research/s3r_d1/PROTOCOL_181_PAPERFOLD.md) · [Code](../../../research/s3r_d1/paperfold_d1_181.py) · [Métriques](metrics.json)

Huit champs comparent les rendements de tranches de trois heures par paires symétriques autour de midi. Même cible et 1 826 dates UTC Bitstamp 2017–21 ; TWIN strictement identique.

| Variante | Exactitude équilibrée | Brier | Décisions changées |
|---|---:|---:|---:|
| TWIN | 54,52 % | 0,247736 | 0 |
| PAPERFOLD | 51,20 % | 0,248706 | 434 |
| Alignement sans miroir | 53,67 % | 0,247635 | 352 |
| Rotation d'une tranche | 52,59 % | 0,248235 | 343 |

Écart −3,32 points contre TWIN, intervalle apparié mensuel 95 % [−5,73 ; −0,84] points et aucune année gagnée sur cinq. Avec 23,76 % du poids équilibré modifié, le problème n'est pas le manque de décisions différentes : changer davantage peut dégrader nettement le score. Les deux témoins battent le miroir en score brut. Ne pas élargir.

Tests miroir et formes opposées, invariance d'unité/futur et détection de lacune. Deux replays strictement identiques, métriques et prédictions privées. Aucune réserve ni PnL. Rejouer avec le cache épinglé, TWIN38 et `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_d1.paperfold_d1_181 --out daily181`.
