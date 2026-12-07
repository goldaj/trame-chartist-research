# D1-180 GAPMAP — budget d'erreurs par régime de volatilité

[Protocole](../../../research/s3r_d1/PROTOCOL_180_GAPMAP.md) · [Code](../../../research/s3r_d1/gapmap_d1_180.py) · [Métriques](metrics.json)

Audit de TWIN gelé sur 1 826 dates UTC Bitstamp 2017–21, sans nouveau modèle. Les coupures sont apprises avant chaque année dans TRAIN. L'écart entre TWIN (54,52 %) et 70 % est 15,48 points ; chaque case dit quelle part de ce déficit correspond à des erreurs déjà commises dans un régime observable.

| Quintile de risque (20 jours terminés) | Jours évalués | Masse d'erreurs | Plafond si toutes corrigées |
|---|---:|---:|---:|
| 1 (le plus calme) | 133 | 3,42 points | 57,94 % |
| 2 | 292 | 7,52 points | 62,04 % |
| 3 | 385 | 9,10 points | 63,62 % |
| 4 | 582 | 14,56 points | 69,08 % |
| 5 | 434 | 10,88 points | 65,40 % |

Aucun quintile seul n'a assez d'erreurs pour atteindre 70 %, même avec un oracle parfait. Les deux quintiles les plus volatils en ont assez en théorie, mais il faudrait corriger **60,84 %** de leurs erreurs pondérées sans en créer. Le risque mesuré cinq jours plus tôt donne 61,41 % et la partition modulo cinq donne 82,16 à 87,05 % sur les couples adjacents. La différence vient en partie de la taille des groupes (coupures TRAIN, populations historiques et test différentes) et ne prouve aucun signal exploitable. Ne pas filtrer l'évaluation ni sélectionner après lecture.

Tests : reconstruction exacte de BA, partition complète, unité et futur, limites TRAIN ; deux passes de métriques identiques et empreinte des affectations. Pas de score candidat, pas de réserve 2022–26, aucune série individuelle publiée.
