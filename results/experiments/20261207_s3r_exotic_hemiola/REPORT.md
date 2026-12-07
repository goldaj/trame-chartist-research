# H1-253 HEMIOLA — deux temps contre trois

[Protocole](../../../research/s3r_exotic/PROTOCOL_253_HEMIOLA.md) · [Code](../../../research/s3r_exotic/hemiola_h1_253.py) · [Métriques](metrics.json)

Huit champs comparent la cohérence signée et l'énergie des mêmes six heures groupées par deux ou par trois. Tous les ratios sont normalisés par la variation absolue. Fenêtre de 24 heures finies, 43 800 origines Bitstamp 2017–21 dont 43 056 ajustées.

| Variante | Exactitude équilibrée | Brier | Décisions changées |
|---|---:|---:|---:|
| CUT22 | 55,714 % | 0,2456420 | 0 |
| HEMIOLA | 55,691 % | 0,2456418 | 138 |
| Grilles tournées | 55,664 % | 0,2456444 | 162 |
| Groupes de trois contre une heure | 55,665 % | 0,2456437 | 160 |

Contre CUT : −0,023 point, intervalle 95 % apparié [−0,079 ; +0,034] point et 19 mois gagnés sur 59. Le gain ponctuel contre les deux témoins est incertain. Brier quasi identique ; 0,315 % de poids équilibré changé. Ne pas élargir. Contrairement à POLYRHYTHM (151), ce test ne confronte pas prix et volume.

Fixture alternée, invariance d'unité, absence de fuite du futur, rejet d'une lacune ; deux passages identiques pour les métriques et prédictions privées. Aucun accès aux années réservées ni ordre. Rejouer avec le cache épinglé, CUT54 et `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_exotic.hemiola_h1_253 --out exotic253`.
