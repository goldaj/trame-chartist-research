# D1-179 MASSWALK — où s'est concentré le volume ?

[Protocole](../../../research/s3r_d1/PROTOCOL_179_MASSWALK.md) · [Code](../../../research/s3r_d1/masswalk_d1_179.py) · [Métriques](metrics.json)

Huit champs comparent la répartition des volumes sur les rangs de prix pendant les heures de hausse et de baisse du jour achevé. Ce n'est pas le transport temporel du cycle 71, ni une reconstruction de transactions au prix exact : on affecte le volume de l'heure au rang de sa clôture.

| Variante | Exactitude équilibrée | Brier | Décisions changées |
|---|---:|---:|---:|
| TWIN | 54,5206 % | 0,247736 | 0 |
| MASSWALK | 54,5202 % | 0,247735 | 86 |
| Volumes unitaires | 54,40 % | 0,247779 | 106 |
| Volumes tournés de six heures | 52,89 % | 0,247911 | 170 |

Sur les 1 826 dates UTC Bitstamp 2017–21, intervalle apparié mensuel 95 % contre TWIN [−0,932 ; +0,944] point et 2/5 années gagnées. Le témoin tourné perd 1,63 point brut mais la borne corrigée reste légèrement négative face à lui (−0,009 point), tandis que le témoin unitaire est proche. Pas d'avantage établi. La comparaison au seul centre n'a pas été isolée ; en l'absence de gain, ne pas élargir. Les 86 changements ont 4,71 % du poids équilibré, insuffisant pour atteindre 70 % par cette seule surcouche.

Fixtures symétrique et contrastée, ex aequo, ligne sans un des deux signes, invariances prix/volume et futur, rejet d'une lacune, TWIN identique. Deux passages identiques pour les métriques et prédictions privées. Aucune réserve 2022–26 ni PnL.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_d1.masswalk_d1_179 --out daily179` avec cache H1 épinglé et référence D1-38.
