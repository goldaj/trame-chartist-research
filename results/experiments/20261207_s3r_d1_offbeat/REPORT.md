# D1-193 OFFBEAT — accentuer une heure sur deux avec le volume

[Protocole](../../../research/s3r_d1/PROTOCOL_193_OFFBEAT.md) · [Code](../../../research/s3r_d1/offbeat_d1_193.py) · [Métriques](metrics.json)

En six groupes de quatre heures, comparer le mouvement signé pondéré par le volume sur les temps impairs et pairs du groupe. Les accents regroupés et le volume uniforme servent de témoins. 1 826 dates UTC Bitstamp 2017–21 ; même TWIN, même TRAIN et même cible.

| Variante | Exactitude équilibrée | Brier | Décisions changées |
|---|---:|---:|---:|
| TWIN | 54,52 % | 0,247736 | 0 |
| Accents alternés avec volume | 52,18 % | 0,248725 | 348 |
| Accents regroupés | 53,04 % | 0,248285 | 230 |
| Accents alternés sans volume | 52,31 % | 0,248785 | 329 |

Écart −2,34 points contre TWIN, intervalle 95 % apparié [−4,47 ; −0,24] points, zéro année gagnée. L'original modifie 19,12 % du poids équilibré et la direction perd ; les deux témoins sont meilleurs en score brut. Pas de preuve pour cette structure musicale, ni raison de la redimensionner.

Tests accents, signe, volume nul, changements d'unité/futur et détection de lacune. Deux replays exacts pour métriques et prédictions privées. Aucune réserve ni PnL. Rejouer avec données épinglées, TWIN38 : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_d1.offbeat_d1_193 --out daily193`.
