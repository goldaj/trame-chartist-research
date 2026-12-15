# Un compteur par run réduit l’ambiguïté sur le retour discret à zéro

Pour une traversée interne du niveau zéro, tester si le volume visé peut être atteint en un nombre admissible de pas de 1 ou 2, avec le bon nombre restant ; une programmation dynamique locale teste aussi si une partition peut sauter le niveau. S’il existe un run où la traversée ne peut pas sauter le zéro, le retour observé est certain.

Sur 15 625 suites : **5 500 retours certains**, 7 321 impossibles, 2 804 ambigus. La masse sans compteur donne 4 158 suites ambiguës. La distinction continu/discret importe : un retour continu existe sans observation exactement à zéro sur 1 870 suites. Les certificats calculés concordent tous avec l’énumération des suites à même représentation. Le compteur réduit l’ambiguïté mais n’est pas invariant si on subdivise artificiellement les observations ; il représente donc une information de grille, pas une propriété de marché. Pas de score prédictif.
