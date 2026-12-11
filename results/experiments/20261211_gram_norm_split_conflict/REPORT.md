# GRAM — Deux pertes de reconstruction, deux dates de coupe

Deux relectures identiques de 59 049 phrases ternaires. **13 264 clôtures (22,46 %)** : 3 888 à la longueur 6, 2 268 à 7, 2 286 à 8, 2 226 à 9 et 2 596 à 10. Les trois extensions constantes ne déplacent aucune clôture. Sur chaque préfixe fermé, le renversement préserve exactement les coûts des deux lecteurs et inverse leur ordre, sans supposer que la recherche du premier arrêt donne le même résultat après renversement.

`0011000110` et `0110001100` ont mêmes extrémités, histogramme, durée et coûts optimaux (écart absolu 3, écart quadratique 2). Les coupes optimales médiane/moyenne sont pourtant **7/2 contre 3/8**. La date de désaccord contient donc de l’ordre temporel que ni l’histogramme ni les coûts minima ne décrivent. À tester sur BTC contre les deux coûts, la durée et les coupes d’accord ; la couverture uniforme n’est pas une estimation de la fréquence de marché.

Reproduction : `node research/trame_parallel/gram_norm_split_conflict.js`. Aucun ajustement ni nouveau compte canonique ici.
