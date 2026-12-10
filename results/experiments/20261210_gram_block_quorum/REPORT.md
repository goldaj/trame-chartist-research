# GRAM · BLOC-QUORUM

Une direction peut dominer les ordres **déjà sortis** du couloir sans dominer tous les ordres possibles. Dans la fixture, 544 ordres sortent par le haut et 64 par le bas, mais 256 n’ont pas encore franchi : le haut représente **89,5 %** des sorties et seulement **63,0 %** de tous les ordres. Au seuil de 75 %, les deux lectures ferment 184 contre 110 des 2 048 mots synthétiques, avec 75 frontières différentes. Les 221 sorties totales ambiguës retrouvent BLOC-SANS-ISSUE. Le dénominateur est un choix de grammaire, pas un détail de normalisation.

Rejouer : `node research/trame_parallel/gram_block_quorum.js`. Deux sorties identiques et 16 cas contrôlés exhaustivement. Les comptes supposent toutes les permutations admissibles dans le témoin, pas des probabilités du marché. Aucun prix ou fit.
