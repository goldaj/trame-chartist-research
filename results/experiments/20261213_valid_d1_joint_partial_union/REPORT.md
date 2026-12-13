# VALID · Même l’union des deux masques ne suffit pas à J+1

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/commit/80135e622f35a65e3070b70aef4b4e8585d6409a) · [Code](check.py) · [Contrôle source](../20261213_d1_pareto_partial_market_support/REPORT.md). Sur 1 826 jours, les 38 fermetures réelles et 150 permutées ont 8 jours en commun : **180 jours** dans l’union. Les erreurs de TWIN dans ce masque se répartissent en 9 (réel seul), 71 (permuté seul), 4 (commun), soit **84 erreurs distinctes**.

Les corriger toutes sans dégrader aucune bonne réponse porterait TWIN de 54,521 % à **59,021 %** au maximum. Il manquerait encore au moins **17 erreurs supplémentaires corrigées parfaitement** hors du masque, même en leur attribuant le poids de la classe la plus favorable. Un sélecteur limité à ces deux déclencheurs ne suffit donc pas sur ce lot, sans que cela préjuge d’un état ouvert ou d’une source orthogonale. L’ordre permuté est un témoin, pas un candidat validé. Deux sorties identiques ; aucun fit, valeur ou cas exporté ni réserve.

Rejouer au même environnement que le contrôle source : `python /chemin/vers/check.py /chemin/vers/check-du-controle-source.py 9bc756501316ce993045bed8ed78c68c38999ff3a594d304d3a825b5963767bd`.
