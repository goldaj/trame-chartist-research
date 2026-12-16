# GRAM — La moyenne et le médian ne prédisent pas la même grandeur

Une prévision de token donne des probabilités, pas une estimation unique de l'amplitude. Sur la loi discrète des représentants d'amplitude :
- l'erreur quadratique est minimisée par la **moyenne**. Ajouter un écart d au point optimal ajoute exactement d² à la perte;
- l'erreur absolue est minimisée par un **médian** pondéré : à gauche et à droite, la masse ne dépasse pas une moitié. En cas d'égalité, un intervalle entier peut être optimal.

Sur 66 distributions jouets à trois amplitudes, utiliser la moyenne pour le MAE perd strictement dans **55** cas, utiliser le médian pour le MSE dans **63**, et les deux solutions coïncident dans 3 cas. Ces scores supposent que le marché tombe exactement sur les représentants de classe. Les amplitudes [1,1,1,1,6] et [3,3,3,3,6] produisent pourtant le même code [0,0,0,0,1] avec les bornes 4 et 8, pour des médianes de 1 et 3 : on ne peut pas récupérer l’information perdue en changeant seulement le décodeur.

Pour interpréter le [test d’amplitude](../20261216_d1_relative_amplitude_loop/REPORT.md), garder ses probabilités figées, scorer le médian pondéré pour l'erreur absolue et la moyenne pour le RMSE. Tester l’effet de décodage séparément de l’effet d’apprentissage et de la direction. Pas de nouveau score BTC. `node check.js`. [Protocole](PROTOCOL.md) · [Code](check.js) · [Scores](results.json).
