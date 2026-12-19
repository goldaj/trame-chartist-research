# Le rythme des mouvements n’est pas celui des pas

[Protocole](PROTOCOL.md) · [Code](check.py). Deux exécutions `python3 check.py` ont produit la même sortie, avec un contrôle indépendant des longueurs par regroupement de signes. Sur les **6 561** chemins synthétiques, **146** groupes à OHLC et effectifs constants ont plusieurs chemins.

| Variation dans un même groupe | Groupes |
| --- | ---: |
| Aucune, dans les deux horloges | 24 |
| Seulement lorsque les pas nuls comptent comme des coupures | 80 |
| Même lorsque les pas nuls sont retirés | 42 |
| Seulement lorsque les pas nuls sont retirés | 0 |

Parmi 254 sous-groupes à plusieurs chemins et à ordre actif identique, 204 ont un rythme par pas variable. Exemple : sept baisses et un pas nul, OHLC identiques. Un pas nul avant toutes les baisses donne une suite de 7 ; placé après la quatrième baisse, la suite maximale vaut 4. L’horloge active donne 7 dans les deux cas. Il faut donc distinguer un test d’ordre actif d’un test de placement des pauses. Un pas nul ne veut pas dire volume nul ni donnée manquante. Sans marché, ce résultat ne quantifie ni la fréquence réelle des pauses ni l’amélioration directionnelle. Aucun cours, entraînement, score ou accès à la réserve.
