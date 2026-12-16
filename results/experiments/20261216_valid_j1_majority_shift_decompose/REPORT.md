# VALID — Le vote perd sa fiabilité, pas seulement ses occasions d’intervenir

| Lot J+1 | Jours évalués | Jours où la majorité change TWIN | Corrections | Nouvelles erreurs |
|---|---:|---:|---:|---:|
| 2020 | 366 | 48 | 34 | 14 |
| 2021 | 365 | 23 | 5 | 18 |

Le gain contre TWIN passe de **+6,02 à −3,62 points**. Dans une décomposition qui pondère également chaque vraie classe, le changement de fréquence du désaccord contribue **+0,31 point** au passage d’une année à l’autre (intervalle par mois [−1,87 ; +1,82]). Le changement du taux de réussite *dans* ces désaccords contribue **−9,96 points** ([−15,13 ; −5,00]). Les deux s’additionnent à −9,65 points au total ([−14,89 ; −4,92]). Il n’y a pas de tirage indéfini sur 4 000 paires de lots mensuels.

La fréquence peut baisser sans expliquer la chute. Ici ce sont surtout les décisions prises dans la même configuration qui se retournent : sur les jours de baisse, 20/25 corrections en 2020 contre 2/15 en 2021; sur les hausses, 14/23 contre 3/8. Cela ne démontre ni régime détectable à l’avance ni cause économique. Le diagnostic utilise la classe future après coup ; ne pas en faire un filtre. Précontrôle UTC et reproduction de la majorité passés ; aucune réserve ouverte. `PYTHONPATH=. python check.py frozen_pressure.py . frozen_parent.py frozen_loader.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Chiffres](results.json).
