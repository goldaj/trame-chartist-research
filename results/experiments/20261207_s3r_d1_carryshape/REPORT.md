# D1-209 — CARRYSHAPE : les formes triées ne battent pas TWIN

Les trajectoires sont détendancées puis comparées par rangs, ce qui distingue des distributions de résidus sans imposer que les inflexions arrivent à la même heure.

| Variante | Exactitude équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN gelé | 54,5206 % | 0,247736 | — |
| CARRYSHAPE | 53,8340 % | 0,247772 | 53 |
| Appariement aux mêmes heures | 53,6054 % | 0,247862 | 126 |
| Référence d'avant-hier | 54,3000 % | 0,247822 | 107 |

−0,687 point vs TWIN, IC95 % apparié [−1,310 ; −0,052]. Aucun pli annuel au-dessus de TWIN, et la référence d'avant-hier est meilleure en point brut. Aucun repère changé.

1 826 clôtures 2017–21 ; fixture de réorganisation, échelle, trou et futur, deux exécutions identiques. Protocole `61d9c4b8481e4e68a5b2fdc22ab295fc5d8cb794`. Code `research/s3r_d1/carryshape_d1_209.py` ; `python -m research.s3r_d1.carryshape_d1_209 --out daily209`. [Métriques](metrics.json). Réserves intactes et aucun ordre.
