# GRAM — Permutation d’excursions à trigrammes conservés

Deux relectures identiques de 177 147 mots ternaires. **1 016 clôtures (0,57 %)** sur 1 288 préfixes éligibles : 216 à longueur 8, 252 à 9, 264 à 10 et 284 à 11. Les deux signes sont également représentés. Aucune clôture ne bouge sous les extensions constantes testées.

`10000010101` et `10101000001` ont les mêmes occurrences de chaque mot de longueur 1, 2 et 3, les mêmes extrémités, la même durée et la même masse. Leur moment signé vaut pourtant **+8 et −8**. Seulement l’ordre des excursions change : on conserve le début et la fin de chaque morceau, pas son emplacement dans la phrase. La rareté de la règle justifie de compter d’abord les closes de TRAIN avant tout ajustement, surtout à J+1. Aucun marché testé, pas de nouveau décompte ici.

Reproduction : `node research/trame_parallel/gram_trigram_loop_swap.js`.
