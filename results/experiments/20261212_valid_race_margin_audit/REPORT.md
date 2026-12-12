# Ordonner les seuils change la confiance, sans franchir le seuil

[Protocole](PROTOCOL.md) · [Code](check.py) · [Pilote H+1](../20261212_h1_volume_range_race/REPORT.md) · [Pilote J+1](../20261212_d1_volume_range_race/REPORT.md). Comparaison exacte avec les mêmes modèles gelés n'utilisant que l'occurrence des franchissements.

| Horizon | Probabilités différentes | Vers le seuil | Perturbation absolue médiane | Distance médiane au seuil | Directions différentes |
|---|---:|---:|---:|---:|---:|
| H+1 | 7 176 / 8 759 | 3 923 | 0,24 point | 6,89 points | 0 |
| J+1 | 311 / 364 | 311 | 4,13 points | 8,65 points | 0 |

Sur aucune origine la variation ne dépasse la marge qui séparait le témoin de son seuil. À J+1 elle réduit la confiance sur 311 jours mais ne change jamais le côté de la décision. Ce n'est pas une raison de déplacer le seuil après lecture : il faudrait un nouveau protocole et un lot réellement distinct. Aucun score de pleine campagne modifié, aucune prédiction par cas publiée.

Rejeu : `PYTHONPATH=. python results/experiments/20261212_valid_race_margin_audit/check.py results/experiments/20261212_d1_volume_range_race/check.py results/experiments/20261212_h1_volume_range_race/check.py`.