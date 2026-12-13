# GRAM · Les côtés possibles se certifient sans énumérer les ordres

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). **233 280 cas** pondérés par multiplicité des mots, soit 2 310 couples multiensemble/état initial. Mettre les sauts positifs d'abord certifie exactement la possibilité d'une sortie haute, et réciproquement pour les négatifs : **zéro écart** avec l'algorithme exact. Cela ne dit pas si la sortie doit arriver dans tous les ordres.

| Bilan | Cas |
|---|---:|
| Sortie garantie par certificat simple | 153 118 |
| Ordre sûr par petits sauts | 9 166 |
| Ordre sûr trouvé par le glouton, en plus | 62 416 |
| Indéterminés par ces certificats | 8 580 (3,68 %) |

Tous les certificats rendus concordent avec la recherche exacte ; les indéterminés sont tous sûrs **pour au moins un ordre** dans ce banc, sans droit de généraliser. Exemple depuis +2, paquet de sauts `−3,−3,−3,+1,+3,+3` : le glouton va à −1 puis à 0, où tout saut restant franchit une barrière. L'ordre `−3,+3,−3,+3,−3,+1` reste intérieur. L'échec glouton n'est donc jamais un certificat de sortie.

**Décision :** calculer les côtés possibles en temps linéaire et publier séparément statut sûr, garanti ou inconnu. Pour des quantités non entières, remplacer le diamètre discret par les conditions correspondantes sur l'intervalle ouvert, sans convertir arbitrairement en petites classes. Aucun marché, aucune prévision.
