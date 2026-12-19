# Déplacer le seuil de TWIN ne peut pas suffire
[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). Tous les seuils réalisables de la marge gelée évalués en regroupant les égalités, plus les décisions constantes. La fixture a validé le calcul après correction de la tolérance flottante, avant de lire les étiquettes. Aucune réserve.

| Lot | Jours appariés | TWIN | Plafond avec un seul seuil choisi après coup |
|---|---:|---:|---:|
| 2020/21 | 731 | 56,32 % | **56,37 %** |
| 2020 | 366 | 56,65 % | 57,88 % |
| 2021 | 365 | 55,70 % | 55,96 % |

En gelant le meilleur seuil 2020 pour l'année suivante, on tombe à **54,24 %** sur 2021. Même après coup, un seul nouveau seuil n'ajoute que **0,05 point** sur les deux ans. Ce diagnostic vise le classement déjà produit par TWIN : une calibration monotone, sans modifier ce classement, ne suffit pas à atteindre 60 % sur ce lot. Ce n'est pas un plafond pour une nouvelle représentation ou un classement conditionnel et pas une performance confirmatoire. Poursuivre les changements d’information ou de classement plutôt que le réglage de la coupure globale.
Deux sorties identiques : `28932a72e5f5e9901ae491ea81b2bf8740f1ae1caa2acbbd28e90db540d31ad7`. `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py TWIN.npz`.