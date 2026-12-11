# GRAM · annulation d’aire et reste spatial

Le calcul entier du contour et la somme des tours signés sur cellules concordent à **36 900 retours** sur les 65 536 mots complets. La coupe stricte n’existe que dans **24 mots** (0,0366 %), tous au pas 8. Inverser le mot ne change ici aucune date de coupe ; c’est donc un mauvais placebo pour tester la frontière à cette longueur.

`01232103` annule les tours de deux cellules différentes ; `01231032` fait deux tours opposés sur la même cellule et annule aussi les moments. Les deux exemples ont mêmes comptes, durée et aire totale. Le signe et la position du reliquat testent un mécanisme d’ordre différent de GRIDLOOP. Mais la rareté justifie un contrôle de support avant le moindre fit, pas l’ajout de seuils après observation.

Deux résultats identiques (`node research/trame_parallel/gram_cancelled_winding_moment.js`). Aucun marché ni score BTC.
