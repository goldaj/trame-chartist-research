# GRAM · L’antiparallèle change quand les corps ne bougent pas

[Protocole](PROTOCOL.md) · [Code](check.cjs) · [Agrégats](metrics.json). Sur **140 625** triplets OHLC synthétiques, **129** émettent. **124 sur 129** (96,12 %) cessent d’émettre si l’on allonge d’une unité au moins une des mèches admissibles, sans modifier aucun corps. Parmi les quatre émissions avec six directions d’allongement admissibles, les quatre sont fragiles : le seul effet de bord de la grille n’explique pas la fragilité observée, mais cet effectif ne justifie aucune extrapolation.

- Poser `m = high + low`. Une unité ne peut annuler une comparaison stricte `m[i] > m[i+1]` que si son écart entier vaut exactement 1. Les sites attendus sortent du test : allonger la mèche basse initiale annule 97 émissions ; allonger la haute finale, 98. Leur inverse ne détruit aucune émission. Le milieu agit différemment sur les deux transitions.
- Les corps et signes clôture ne changent jamais. Les assertions de réflexion, de translation et de symétrie des arêtes ajout/retrait passent.
- Implication pour le [pilote J+1](../20261215_d1_midclose_antiparallel/REPORT.md) : **mesurer la marge des deux transitions avant d’envisager un nouveau modèle**. Comparer les émetteurs à un témoin apparié, et tracer séparément les frontières exactement à un tick. Ce test n’est ni un taux de fragilité du BTC ni un score de prévision.

Rejeu : `node check.cjs`. Aucun prix, aucun modèle ajusté, aucune réserve.
