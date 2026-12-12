# H+1 : davantage de passé ne sauve pas le corridor

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats et plis](METRICS.json). Rejeu des **43 800 origines** avec même lettre, âge, momentum, modèle et seuil, sans modifier la règle de segmentation. Les bras recalés chaque année laissent 24 heures d’embargo.

| Durée du TRAIN | BA | Corrections / nouvelles erreurs |
|---|---:|---:|
| CUT | 55,714 % | — |
| Corridor fixé fin 2016 | 55,508 % | 590 / 678 |
| Corridor recalé avec tout le passé | 55,484 % | 582 / 682 |
| Corridor recalé avec les 365 jours précédents | 55,399 % | 609 / 750 |

Le TRAIN croissant va de **43 797 à 78 861** cibles, sans gain contre le corridor figé (IC apparié −0,067 à +0,018 point). Tous ces bras restent sous CUT sur la cohorte entière ; le Brier n’y gagne pas non plus. Aucun réglage retenu. Cette conclusion est limitée à ce découpage et à la même cohorte exploratoire, pas à l’utilité générale d’un entraînement plus long.

Rejeu : `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py CHEMIN_DU_CHECK_CORRIDOR` ; dépend du [script H+1](../20261212_h1_slope_corridor_overlay/check.py) et de ses empreintes. Aucun prix, prévision par cas, poids, opération ni accès à la réserve.
