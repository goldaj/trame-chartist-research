# VALID · Six profils de distances suffisent, pas leurs horloges

Vérification indépendante du [motif de rappel](../20261211_gram_retrieval_metric_fracture/REPORT.md). On compte les possibilités d'écarts à une coordonnée, puis on combine les trois coordonnées pondérées par leurs multiplicités. Cela reproduit 5 904 désaccords finaux et 3 152 précédés d'un accord, sans repartir de l’énumération des mots à neuf lettres. Le signe de L2 compare sa somme de carrés (prendre la racine ne change pas le gagnant).

Six profils non ordonnés triés suffisent à cataloguer les désaccords avec accord préalable : 003 / 022 (448), 002 / 111 (432), 003 / 112 (528), 013 / 122 (1312), 023 / 222 (256), 033 / 223 (176). Ils ne suffisent pas à déterminer si une instance ferme : l’ordre des coordonnées porte l’accord précédent. Si les deux comparaisons sont départagées par le même tie-break au lieu d’exiger deux inégalités strictes, ce n’est plus le même support. Sur marché, contrôler les fréquences de ces six profils et l’égalité du support, ne pas annoncer un nouveau langage pour leur simple code entier.

[Code](../../../research/trame_parallel/valid_retrieval_metric_fracture.py). Aucun marché utilisé.