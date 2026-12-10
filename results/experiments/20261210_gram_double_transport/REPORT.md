# GRAM — somme et moment temporel doivent se rééquilibrer

Les mots `− + − + −` et `− + + − −` ont les mêmes extrémités et histogrammes, et leur première somme nulle arrive au pas 2. Seul le second a une aire signée cumulée nulle à la fermeture, au pas 4. À somme nulle, la condition d’aire est exactement l’égalité des moments temporels des mouvements positifs et négatifs.

Sur **88 560 mots**, la somme seule ferme 59 642 fois ; la double condition ferme plus tard dans **6 416** cas et pas du tout dans les 53 226 autres cas où la première règle ferme. Deux passes exactes, symétrie de signe et pérennité des préfixes contrôlées. [Protocole avant test](https://github.com/goldaj/trame-chartist-research/commit/9a52a94ed97bd51b008971524bb822437229a82d). À tester face à une fenêtre de durée appariée, pas encore un résultat de marché.
