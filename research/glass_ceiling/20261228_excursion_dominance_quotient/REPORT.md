# Quotient exact de la dominance d'excursions

[Protocole préalable](PROTOCOL.md), `7ceecd1efea3dd12b64fbfe16e9a77cd766f256a`. 19 683 suites ternaires de 9 points et 6 561 marches de 8 pas ternaires, deux exécutions identiques. Toutes les assertions passent.

## Lemme

Soient m=min(w), M=max(w), R=M−m, U et D les plus grandes excursions respectivement ascendante et descendante, bornées à zéro. Si R>0, alors :
- U=R si et seulement si un point minimum précède strictement un point maximum. En effet toute différence est au plus R ; l'égalité exige les deux extrêmes.
- D=R si et seulement si un point maximum précède strictement un point minimum, par le même raisonnement.
- Au moins l'une des deux conditions est vraie : prendre une occurrence de chaque extrême distinct ; l'un précède l'autre. 

Donc sign(U−D) = indicatrice(min avant max) − indicatrice(max avant min). Quand R=0, U=D=0. Si tous les points sont distincts, la dominance est exactement l'ordre des deux extrêmes globaux ; **les magnitudes des excursions sont inutiles pour ce champ**. Avec égalités, garder première et dernière occurrence, ou deux drapeaux d'ordre. Le simple ordre des premières occurrences n'est plus suffisant : la suite (−1,0,−1) contient les deux excursions complètes, signe DOM=0 mais ordre des premières occurrences=+1. Ce contre-exemple est minimal (3 points). 

Autre conséquence : si R>0, ORDER (signe de la différence des indices de fin) ne peut pas être nul. Au moins une excursion de longueur R finit à l'extrême global opposé à son départ. L'autre excursion positive ne peut finir au même extrême, car cela exigerait un départ au-delà du domaine [m,M]. Si elle est vide, son indice de fin conventionnel est 0, différent de celui de l'excursion positive. ORDER=0 exactement quand R=0. Ainsi seuls 7/9 états (DOM,ORDER) sont réalisables, y compris le cas constant ; les deux états DOM=±1 et ORDER=0 sont impossibles. Les sept états restants ont bien des témoins dans les deux familles de fixtures. Ceci n'est pas une prédiction ni un échantillonnage du marché.

| Famille | Suites | États possibles | Première occurrence discordante | Deux sens couvrant la portée entière | Constantes |
|---|---:|---:|---:|---:|---:|
| Valeurs ternaires | 19683 | 7 | 16062 | 16062 | 3 |
| Marches ternaires | 6561 | 7 | 1402 | 1402 | 1 |

La cardinalité des états réalisables ne dit rien de leur fréquence de marché. Un prior uniforme nominal sur DOM×ORDER attribue 2/9 de sa masse à des états irréalisables ; ne pas en conclure que corriger le prior améliore la direction (autres tests ont invalidé ce raccourci). [Code](run.js) et [résultats synthétiques](metrics.json). Aucun fit ni données de marché, réserve fermée, pas de nouveau score. 
