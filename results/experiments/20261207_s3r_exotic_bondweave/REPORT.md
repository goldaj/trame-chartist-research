# H1-267 BONDWEAVE — taux et dollar dans le même token

[Protocole](../../../research/s3r_exotic/PROTOCOL_267_BONDWEAVE.md) · [Code](../../../research/s3r_exotic/bondweave_h1_267.py) · [Métriques](metrics.json)

Variations sur cinq séances de la pente du Treasury 10–2 ans et du dollar large, termes d'interaction et témoins exacts. 738 séances communes ; disponibilité conventionnelle D+10, pas de garantie de vintage, signal périmé après cinq jours supplémentaires. 43 800 origines Bitstamp H1 2017–21 ; 25 511 origines admissibles et 24 120 ajustées après minimum TRAIN.

| Variante | Exactitude équilibrée | Brier | Décisions changées |
|---|---:|---:|---:|
| CUT22 | 55,7143 % | 0,2456420 | 0 |
| Interaction taux × dollar | 55,7165 % | 0,2456427 | 7 |
| Carrés séparés sans interaction | 55,7165 % | 0,2456426 | 7 |
| Dollar retardé de cinq séances | 55,7188 % | 0,2456427 | 8 |

L'écart brut de +0,0022 point contre CUT (intervalle 95 % apparié [−0,0093 ; +0,0137] point) est entièrement compatible avec zéro. Le témoin sans interaction a le même score, et le témoin retardé est légèrement devant ; les sept décisions modifiées ne pèsent que 0,016 % du score équilibré. Pas d'élargissement ni de nouvelle référence.

Fixtures âge, décalage/calendrier, péremption, unité et futur. Deux replays exacts pour métriques et prédictions privées. Aucune réserve 2022–26 ni PnL. Rejouer avec caches officiels, CUT54 et `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_exotic.bondweave_h1_267 --out exotic267`.
