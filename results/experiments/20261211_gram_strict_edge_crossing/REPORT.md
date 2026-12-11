# Un trajet peut se croiser sans repasser par un sommet

Sur **65 536** mots, **21 222 (32,38 %)** ont un croisement propre avant toute revisite de sommet, contre 28 228 sans la garde. 2 506 fermetures croisent plusieurs anciennes arêtes au même pas. Exemple : `(0,0), (−1,2), (−2,0), (−1,1), (0,2)` ; la dernière arête croise la première sans répéter un sommet.

La variante à quatre diagonales unitaires ne ferme jamais. Tous les sommets restent dans la même parité de `x+y`, alors que deux diagonales opposées d’une même case ont des extrémités de parités opposées. Ajouter des pas unitaires supplémentaires ne corrigerait pas cette variante. C’est un témoin géométrique de couverture, pas une preuve de prévision. Aucun test BTC dans ce rapport.