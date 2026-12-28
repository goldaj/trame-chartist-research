# Plafond des partitions d'amplitude monde · null conditionnel exact

**Une partition plus riche peut dépasser 60 % même sous une absence programmée d'information additionnelle.** Ce n'est pas une prévision. [Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/745184c644d7db48cabd9437f199f189c9fa49da/research/glass_ceiling/20261228_world_range_partition_null/PROTOCOL.md), [code](run.py), [agrégats](metrics.json). 16 SHA, 284 fixtures exhaustives, 176 évaluations diagnostiques (dont COUNT répété), deux replays identiques SHA256 bd57b4beab1783bb1c9050d5979b84a033a65ed3d66c5c08781605c24253ef87. Aucun nouveau modèle ni réserve.

Conditionnement par COUNT, étiquettes échangeables à l'intérieur de chaque cellule de ce contexte. La somme des maxima conditionnels donne l'espérance exacte de la meilleure BA après subdivision des cellules, sans supposer que le modèle sache choisir la bonne direction. Pour le BTC 2020/21, le plafond non causal de COUNT seul est 59,495 %.

| Partition BTC 2020–21 | Oracle observé | Espérance null | Δ obser.−null (pp) | Cellules ≤5 |
|---|---:|---:|---:|---:|
| COUNT | 59,495 | 59,495 | 0,000 | 0/8 |
| PEER-RANGE | 60,898 | 61,168 | -0,270 | 7/32 |
| PEER-ABS | 60,585 | 60,964 | -0,378 | 8/31 |
| PEER-EXCESS | 61,762 | 61,232 | 0,530 | 7/32 |
| LAG-RANGE | 61,603 | 61,196 | 0,407 | 4/32 |
| LAG-EXCESS | 61,228 | 61,232 | -0,004 | 4/32 |
| OWN-RANGE | 59,841 | 59,997 | -0,156 | 0/16 |
| OWN-ABS | 59,495 | 59,897 | -0,402 | 2/15 |
| JOINT-RANGE | 62,476 | 63,071 | -0,595 | 28/62 |
| JOINT-EXCESS | 62,629 | 63,079 | -0,450 | 27/60 |
| JOINT-LAG-EXCESS | 62,791 | 63,316 | -0,525 | 24/62 |

PEER-EXCESS est au-dessus de l'espérance conditionnelle dans les quatre sous-cohortes BTC : 2019 TRAIN 3,386 pp, 2019 DEV 1,686 pp, 2020 TRAIN 2,957 pp, 2020 DEV 0,530 pp. Ce supplément diminue fortement hors fit, et le décodeur causal précédent fait 51,362 % sur 2020–21. JOINT-EXCESS atteint 62,629 % en ayant les réponses, mais même le null atteint 63,079 % en moyenne. La richesse est donc une capacité de classement, pas une justification d'un modèle plus profond.

Sur 2020–21, excès positif (descriptif) pour 2/10 raffinements BTC, 1/10 ETH, 4/10 XRP et 6/10 LTC. Ces comparaisons ne sont pas un test de marché : la structure temporelle n'est pas préservée par ce null et les cohortes ont déjà servi. On ne sélectionne aucun champ sur ces résultats. Si l'on veut établir la stabilité d'une information, vérifier une règle TRAIN-only sur éditions non utilisées ; pas de retuning sur ces dates. La réserve reste fermée.
