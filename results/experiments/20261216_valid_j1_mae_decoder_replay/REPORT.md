# VALID — Le médian rend le score d’amplitude équitable, mais il n’apprend pas de variation ici

| Décodage / erreur absolue en points de base | 2020 | 2021 |
|---|---:|---:|
| Médiane TRAIN constante | 181,031 | **208,916** |
| Token brut en ligne, moyenne pondérée | 197,375 | 211,502 |
| Token brut en ligne, médian pondéré | **180,942** | 208,981 |
| Token relatif en ligne, moyenne pondérée | 199,685 | 248,025 |
| Token relatif en ligne, médian pondéré | 183,589 | 230,889 |

Le médian pondéré attribue **exactement la même amplitude brute à chaque jour** dans ces deux années. Les compteurs figés et mis à jour donnent les mêmes prévisions médianes; la normalisation relative varie avec son échelle, mais son décodeur ne profite pas non plus de la mise à jour dans ce test. Face à la médiane TRAIN, le gain absolu est **+0,089 point de base** en 2020 (intervalle par mois +0,014 à +0,169) et **−0,065** en 2021 (−0,101 à −0,024). Il s'agit d'une constante de quantification proche de la médiane historique, pas d'un gain du modèle. La moyenne reste comparativement intéressante pour le RMSE car elle pondère davantage les grandes erreurs; ce n'est pas une supériorité au MAE.

Mêmes probabilités, alphabets, horloge et tests de mutation future qu’au [pilote](../20261216_d1_relative_amplitude_loop/REPORT.md), deux scores du décodeur moyen reproduits exactement. Direction TWIN inchangée, réserve fermée. `PYTHONPATH=. python check.py frozen_loader.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Scores](results.json).
