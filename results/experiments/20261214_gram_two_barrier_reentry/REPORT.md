# Réentrée après les deux barrières : l’ordre n’est pas récupérable à partir des comptes

196 830 préfixes comparés entre l’automate et une recherche directe, sans divergence. Sur 19 683 chemins de neuf pas, 22 émettent (0,112 % sur cette grille synthétique ; huit pas sont nécessaires).

Les chemins `0 -1 -2 -1 0 1 0 1 2 1` et `0 -1 -2 -1 0 1 2 1 0 1` ont mêmes OHLC, même côté initial, mêmes comptes de pas et même multiensemble des transitions dirigées. Seul le second émet, au pas 8. Un autre couple au même témoin émet aux pas 9 ou 8. L’ordre ne se résume donc pas à un comptage des transitions, mais la règle est sévère. Avant tout fit : compter les cas champ ouvert/clos sur un corpus de prix, et vérifier que le masque couvre assez d’origines pour changer la référence. Aucun score marché.

[Protocole](PROTOCOL.md) · [Code](gram_two_barrier_reentry.py) · [Mesures](metrics.json).