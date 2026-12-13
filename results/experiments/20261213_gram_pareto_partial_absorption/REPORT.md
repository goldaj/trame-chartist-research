# GRAM · Avec un alphabet borné, attendre ne garantit pas une coupure

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/commit/6dcb085ffdf1608740339339cc597b722f6e3195) · [Code](check.py). [Joint partiel](../20261213_gram_pareto_partial_join/REPORT.md), lettres iid uniformes synthétiques. Comptage exact sur les fronts, et résolution rationnelle de la probabilité d’atteindre un joint à temps illimité. Les résultats à cinq lettres reproduisent l’énumération précédente ; deux rejeux identiques.

| Grille | Avant ou à 5 | 12 | 24 | 60 | Quel que soit l’horizon |
|---|---:|---:|---:|---:|---:|
| 3×3 | 0,549 % | 2,942 % | 3,329 % | 3,333 % | **3,333 %** (1/30) |
| 4×4 | 1,087 % | 7,423 % | 10,632 % | 10,978 % | **10,979 %** (7121291/64864800) |

**La raison :** un symbole déjà dominé laisse l’état inchangé ; tout autre ajout qui ne ferme pas agrandit strictement l’ensemble des points dominés. Une fois le coin maximal rencontré, il reste seul sur le front et rend un joint partiel impossible. Augmenter la durée finit donc par accumuler des fenêtres structurellement mortes dans ce cas d’école. Une réinitialisation du front serait une **autre règle** ; elle devrait être déclenchée et contrôlée explicitement avant la prochaine lettre, pas reconstruite à la fin.

Ce n’est pas une borne pour des bougies réelles ni pour une grille alimentée avec une autre loi : mesurer en TRAIN les fréquences du coin, de l’absorption et de la fermeture avant tout backtest. Aucun score, fit ou accès à la réserve.
