# H1-265 WHISKER — quand un mouvement domine plusieurs échelles

[Protocole](../../../research/s3r_exotic/PROTOCOL_265_WHISKER.md) · [Code](../../../research/s3r_exotic/whisker_h1_265.py) · [Métriques](metrics.json)

Huit champs : par largeur 1, 2, 4 et 8 heures, énergie signée et part signée du plus grand bloc. Les mêmes 32 heures terminées sont lues à toutes les échelles. 43 800 origines Bitstamp H1 2017–21 ; 43 056 ajustées.

| Variante | Exactitude équilibrée | Brier | Décisions changées |
|---|---:|---:|---:|
| CUT22 | 55,714 % | 0,245642 | 0 |
| Énergie quadratique signée | 55,644 % | 0,245628 | 986 |
| Amplitudes seules | 55,626 % | 0,245626 | 863 |
| Agrégation sur rendements tournés | 55,572 % | 0,245616 | 1 137 |

Écart −0,070 point contre CUT, intervalle 95 % apparié [−0,221 ; +0,076] point, 26 mois gagnés sur 59. L'ordre original est devant les deux témoins en exactitude brute, mais aucune borne corrigée positive ; les deux témoins font mieux en Brier. L'original modifie 2,252 % du poids équilibré. Ne pas élargir.

Tests impulsion, ex aequo, échelle/futur et rejet de lacune ; deux passages identiques pour les métriques et prédictions privées. Aucune réserve ni PnL. Rejouer avec données épinglées, CUT54 et `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_exotic.whisker_h1_265 --out exotic265`.
