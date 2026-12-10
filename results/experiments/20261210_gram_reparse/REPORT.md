# GRAM · MOT-REPARTI

Le lexique complet donne **zéro** séparation sur 59 049 mots. Ce n’est pas un manque d’échantillon : si tous les sous-mots d’un motif sont autorisés, on peut remplacer les premiers morceaux d’une segmentation optimale par le plus long motif possible, puis garder le suffixe de l’éventuel morceau chevauché, sans augmenter le nombre de morceaux. Répéter cet argument ramène au découpage glouton.

Si seul le premier bigramme est retenu, en plus des trigrammes et des lettres, le contrôle se sépare : **774** coupes, contre 774 avec lexique inversé mais 1 452 frontières différentes ; 970 coupes avec lexique trié. À lexique égal `00001`, `00001` et `00010` ont les mêmes effectifs, mais seuls les premiers cinq symboles du premier mot donnent un coût global strictement moindre (2 au lieu de 3). Le lexique est figé avant le second fragment, et une coupe émise n’est pas révisée.

Rejouer : `node research/trame_parallel/gram_reparse.js`. Deux sorties identiques. Aucun prix ni mesure prédictive.
