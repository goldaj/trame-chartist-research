# GRAM — Deux métriques, deux appariements préférés

Deux relectures identiques de 1 048 576 suites de cinq points. **9 792 clôtures** : 5 120 à quatre points et 4 672 à cinq. Les deux sens sont également fréquents. Sur les paires 4 points sans trou, 320 des 65 536 cas opposent strictement les deux métriques ; une égalité dans l’une ne suffit pas.

Collision : même paire source **(0,0), (0,3)** ; cibles **(0,0), (3,1)** ou **(0,1), (3,0)**. Les histogrammes marginaux de la cible sont identiques, mais les écarts direct–croisé, en Manhattan et Chebyshev, passent de **−2/−3** (accord) à **+2/−1** (opposition). Échanger l’ordre de la cible change les deux signes ; prolonger une clôture ne la déplace pas. Avant ajustement, vérifier que ce contraste apparaît assez en TRAIN ; utiliser l’accord et les égalités comme témoins, sans postuler un gain.

Reproduction : `node research/trame_parallel/gram_norm_matching.js`. Aucun marché.
