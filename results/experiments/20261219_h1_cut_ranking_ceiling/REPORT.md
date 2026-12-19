# CUT : même le seuil choisi avec les réponses ne gagne que 0,05 point
[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 17 520 heures de monitoring 2020/21, aucun remplissage, seuil zéro conforme au score CUT historique. L’énumération groupée donne le plafond **exact pour un seuil unique**, pas un intervalle d’incertitude.

| Lot | Heures | CUT | Meilleur seuil choisi après coup |
|---|---:|---:|---:|
| 2020/21 | 17 520 | 55,31 % | **55,36 %** |
| 2020 | 8 760 | 56,83 % | 57,00 % |
| 2021 | 8 760 | 53,81 % | 53,82 % |

Le choix 2020 figé puis reporté en 2021 fait **53,69 %**, inférieur à CUT. Comme [à J+1](../20261219_d1_twin_ranking_ceiling/REPORT.md), la marge de gain sur les dates historiques ne se trouve pas dans le réglage de la coupure globale ; il faudrait identifier autrement les cas qui vont monter ou non. Ce n'est pas une borne pour un routeur contextuel ou un nouveau modèle. Aucun seuil publié, aucune réserve ni validation confirmatoire.
Deux sorties identiques : `507cd60cc7c4ec5b49661cc112ac72b597acf74e5cc33c25a0b745b103a8fa86`. `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py CUT.npz`.