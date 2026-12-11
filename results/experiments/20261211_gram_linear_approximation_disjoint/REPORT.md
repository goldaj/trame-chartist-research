# GRAM · Les courbes simplifiées de même taille peuvent avoir des coupes incompatibles

Lire les lettres (−2,−1,+1,+2) comme des déplacements de hauteur. Pour chaque tronçon, la droite est celle qui joint les extrémités. Comparer les partitions optimales en nombre de tronçons avec deux contraintes : une erreur de pic ≤1 ou une erreur moyenne aux points intérieurs ≤0,5. Les inégalités sont calculées exactement avec des entiers. Fermer au premier préfixe 4–8 lorsqu'un accord devient impossible **malgré le même nombre minimum de tronçons**.

## Résultat synthétique

Seulement **2 mots sur 65 536 (0,0031 %)** ferment, à huit lettres. Le plus simple : −2,−1,−1,−1,−2,−2,+1,−1. Les deux approches requièrent deux tronçons ; coupe en position **6** pour le pic, **1** pour la moyenne (masques 64 et 2). En permutant les deux dernières lettres, mêmes comptes mais pas de fermeture.

Le témoin sans condition d'égalité ferme 29 784 fois ; presque entièrement le même nombre que la différence simple de nombres de tronçons (29 782). Ce quasi-alias suggère de ne pas confondre désaccord des coupes et désaccord de complexité. Un seul test préspécifié de couverture peut décider si la règle fine mérite un fit ; ne pas ajuster de seuil après cette mesure. Aucun score BTC.

[Code](../../../research/trame_parallel/gram_linear_approximation_disjoint.py) · [Métriques](metrics.json). Deux sorties identiques.
