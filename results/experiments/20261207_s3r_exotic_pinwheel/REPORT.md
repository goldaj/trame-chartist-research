# H1-255 PINWHEEL — les triangles prix–volume tournent-ils dans le bon sens ?

[Protocole](../../../research/s3r_exotic/PROTOCOL_255_PINWHEEL.md) · [Code](../../../research/s3r_exotic/pinwheel_h1_255.py) · [Métriques](metrics.json)

Huit triplets horaires terminés donnent huit aires signées en coordonnées *part du rendement absolu* et *part du volume*. 43 800 origines Bitstamp H1 2017–21 ; 43 056 ajustées.

| Variante | Exactitude équilibrée | Brier | Décisions changées |
|---|---:|---:|---:|
| CUT22 | 55,714 % | 0,245642 | 0 |
| Orientation réelle | 55,673 % | 0,245634 | 264 |
| Sans le signe | 55,687 % | 0,245636 | 134 |
| Rotation des volumes d'une heure par triplet | 55,741 % | 0,245619 | 358 |

Écart −0,042 point contre CUT, intervalle apparié mensuel 95 % [−0,097 ; +0,015] point, 20 mois gagnés sur 59. Le témoin en rotation fait mieux dans les deux métriques ; son léger dépassement brut de CUT ne démontre pas un effet ni une nouvelle référence. Les décisions modifiées par PINWHEEL représentent 0,603 % du poids équilibré. Ne pas élargir cette orientation sous cette forme.

Fixtures orientation/inversion/colinéarité, échelle, isolement du futur et lacune ; deux replays identiques pour les métriques et prédictions privées. Aucune réserve 2022–26 ni PnL. Rejouer avec le cache épinglé, CUT54 et `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_exotic.pinwheel_h1_255 --out exotic255`.
