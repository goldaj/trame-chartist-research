# H+1 — Un peu de mémoire figée aide ; remonter plus loin n’ajoute pas de gain établi

Chaque variante a le même poids total de prior. La moitié peut venir des fréquences contextuelles apprises avant le test : 8 759 exemples pour la variante un an, 52 601 puis 70 121 pour la version longue. Les nouveaux retours sont intégrés dans la même fenêtre roulante en parallèle.

| Score de distribution d’amplitude, plus bas = meilleur | 2018–19 | 2020–21 |
|---|---:|---:|
| Prior général roulant seul | 0,16937 | 0,19121 |
| Moitié contexte appris sur un an | 0,16818 | 0,19084 |
| Moitié contexte appris sur tout le passé admissible | 0,16811 | 0,19081 |

Les deux ajouts de mémoire contextuelle améliorent légèrement ce score par rapport au témoin. En revanche, la version longue ne bat pas de façon démontrée celle d’un an : écarts **0,000069** et **0,000034** seulement, intervalles contenant zéro. Ce test n’établit pas non plus que le nombre d’exemples explique ces écarts, puisque la période change avec lui. La performance à un an est presque identique et coûte moins à reproduire. Toujours les mêmes 17 520 heures par lot et niveau des seuils. Sens inchangé, réserve fermée. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
