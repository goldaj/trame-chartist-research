# GRAM — Une suppression survivante

Deux relectures identiques, 246 fermetures sur 19 683 mots, contre 180 pour la règle stricte, dont 72 mots communs (dates de clôture pas nécessairement identiques). 216 fermetures à longueur 7, 18 à 8 et 12 à 9. Aucun changement après permutation des trois lettres.

`0102120` et `0121020` ont les mêmes effectifs de lettres et de plus petits carrés [0,1,1,2,2] ; la suppression survivante est à l’indice intérieur 5 pour le premier et 1 pour le second (indices zéro-based dans le mot). Le cas `0102012` en donne un autre, à 4. La position n’est donc pas déterminée par les deux histogrammes. La variante n’est pas un simple sur-ensemble : tester contre règle stricte, durée et position masquée plutôt que comparer seulement le nombre de clôtures. Aucun résultat de marché.
