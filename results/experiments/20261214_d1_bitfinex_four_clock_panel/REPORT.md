# J+1 — 279 fenêtres ne forment que 50 jours observés aux quatre horaires

Sur les 108 journées planifiées, avec le cache au point 381 et SHA vérifiés :

| Année | Quatre créneaux bruts | Au moins trois | Maximum futur à quatre* | Mois couverts à quatre |
|---|---:|---:|---:|---:|
| 2019 | 17 | 23 | 22 | 9 |
| 2020 | 11 | 24 | 16 | 7 |
| 2021 | 22 | 24 | 27 | 9 |
| Total | **50** | **71** | **65** | — |

*Le maximum suppose que tous les créneaux encore non tentés réussissent, sans réacquisition des fichiers perdus ni répétition des tentatives. Au seuil de trois créneaux, ce maximum serait de 83 jours. Mais on ne peut pas supposer que le créneau absent est interchangeable : en 2020, sur 13 journées à trois créneaux, neuf manquent 01 h ou 07 h UTC. Aucun dimanche en 2020 n’atteint quatre créneaux, même sous le maximum optimiste.

Quatre fois 12 minutes ne constituent pas une mesure de la journée entière. Ce contrôle plaide pour séparer masque d’observation et information apportée par le flux ; ne pas relâcher le seuil après coup pour appeler les jours repêchés une validation. Aucun label, score ou fit. Gel `28d2bd53182bb9dcf63c425b19da676ddb372538`, rejeu `python run.py CACHE_BITFINEX_GELÉ`.
