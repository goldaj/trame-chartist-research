# H1-261 REED — phase musicale des douze accents les plus forts

[Protocole](../../../research/s3r_exotic/PROTOCOL_261_REED.md) · [Code](../../../research/s3r_exotic/reed_h1_261.py) · [Métriques](metrics.json)

Les douze retours les plus forts des 48 dernières heures terminées deviennent des impulsions signées. Six champs mesurent leur phase par paires cosinus/sinus sur trois fréquences fixes. Cohorte de 43 800 origines horaires Bitstamp 2017–21 ; 43 056 ajustées.

| Variante | Exactitude équilibrée | Brier | Décisions changées |
|---|---:|---:|---:|
| CUT22 | 55,714 % | 0,245642 | 0 |
| Accents signés | 55,689 % | 0,245630 | 319 |
| Accents non signés | 55,662 % | 0,245639 | 235 |
| Accents tournés différemment par quart | 55,684 % | 0,245604 | 489 |

Écart −0,025 point contre CUT, intervalle 95 % apparié [−0,111 ; +0,059] point, 27 mois gagnés sur 59. Le gain brut en Brier n'établit pas l'utilité de la phase réelle : le témoin par quarts a un meilleur Brier. L'original ne modifie que 0,727 % du poids équilibré et n'avance pas.

Fixtures fréquence isolée, signe, ex aequo, échelle/futur et rejet de lacune ; deux replays identiques pour les métriques et prédictions privées. Aucune réserve ni PnL. Rejouer avec données épinglées, CUT54 et `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_exotic.reed_h1_261 --out exotic261`.
