# D1-189 TOLLGATE — le réseau contre le volume de marché

[Protocole](../../../research/s3r_d1/PROTOCOL_189_TOLLGATE.md) · [Code](../../../research/s3r_d1/tollgate_d1_189.py) · [Métriques](metrics.json)

Comparer les changements du ratio frais totaux de réseau Coin Metrics en BTC / volume BTC/USD Bitstamp en BTC sur trois semaines terminées. Le même jour est apparié sur les deux sources, bloc le plus récent fini au moins deux jours avant l'origine. Ce délai est conventionnel et ne garantit pas un vintage réel. Ce ratio n'est ni la part mondiale de Bitstamp ni une mesure de coût par transaction. 1 826 dates UTC 2017–21 ; 1 706 ajustées après minimum TRAIN.

| Variante | Exactitude équilibrée | Brier | Décisions changées |
|---|---:|---:|---:|
| TWIN | 54,52 % | 0,247736 | 0 |
| Ratio frais/volume | 53,01 % | 0,248123 | 166 |
| Frais seuls | 53,15 % | 0,247825 | 191 |
| Volume seul, sens inversé | 53,13 % | 0,247949 | 99 |

Écart −1,51 point contre TWIN, intervalle 95 % apparié [−3,19 ; +0,20] points, 16 mois gagnés sur 56. Les deux témoins font légèrement mieux, le ratio n'est pas à élargir. Il modifie 9,05 % du poids équilibré, insuffisant à lui seul pour atteindre 70 %.

Fixtures proportionnalité, délai, échelle, isolement du futur et trou ; deux replays identiques, métriques et prédictions privées. Aucune réserve 2022–26 ni PnL. Rejouer avec données épinglées, TWIN38 et `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_d1.tollgate_d1_189 --out daily189`.
