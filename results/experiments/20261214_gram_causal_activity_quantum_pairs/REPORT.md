# GRAM — Apparier deux flux à activité égale, sans connaître leur volume final

Pour un même rang de masse, l’avance de l'un des flux n'est observable que lorsque **les deux** ont atteint ce rang. Associer uniquement à l’heure du premier flux anticipe la clôture dans les **280 / 280** mots fermés : une unité de temps en médiane et jusqu’à trois. La fermeture est définie par la première inversion d’une avance non nulle, pas par son montant final.

Fixture : les dates d’atteinte `(0,1,4) / (0,2,3)` et `(0,1,5) / (0,2,4)` ont mêmes masse, horizon, délai cumulé nul et dernier signe. Leurs mots ferment pourtant à **4** et **5**. Les **8 575 préfixes** des 1 225 paires sont vérifiés en ligne contre calcul direct et censure correcte. Fixer un rang central comme fraction de la masse finale échoue au contrôle : ajouter des événements après le préfixe change le rang de lecture du préfixe.

Peut servir à comparer deux mécanismes en horloge d’activité, à condition de figer comment une unité est normalisée dans chaque flux et de conserver une durée témoin. Une inversion de rang n’est pas à elle seule une direction BTC. Aucun marché, aucun ajustement. Gel `89737a4515e3412e6a5d1b3879bcdb07f8b33380` ; rejeu `python run.py`.
