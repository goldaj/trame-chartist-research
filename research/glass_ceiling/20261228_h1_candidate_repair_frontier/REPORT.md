# Frontière exacte de réparation candidate H+1

**Ce qui manque au routeur est mesurable.** Le menu des bascules issues du meilleur type exclusif a un oracle à 64–67 %, mais il faut sélectionner assez de corrections et peu d'erreurs. [Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/9e93bbac9a4548b24b70a8985b373514411aad8d/research/glass_ceiling/20261228_h1_candidate_repair_frontier/PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json) · [Source figée](https://github.com/goldaj/trame-chartist-research/blob/afe35fcd8bb6e0f7906832e19aecaffca08763d9/results/experiments/20261228_h1_emission_repair_calibration/metrics.json). 1 323 fixtures exhaustives, deux exécutions identiques. Aucun modèle, données individuelles, nouvelle simulation ou réserve.

| Lot | Bascules possibles | Réparations / dommages si toutes prises | Minimum sans dommage pour 60 % | Maximum de bascules encore compatible avec 60 % (optimiste) |
|---|---:|---:|---:|---:|
| 2019AugSep | 315 | 133 / 182 | 68 | 198 (toutes 133 réparations) |
| 2019NovDec | 361 | 151 / 210 | 44 | 258 (toutes 151 réparations) |

Les fractions minimales de réparations sans dommage sont 51,128 % et 29,139 %. En choisissant exactement 100 bascules, il faut au moins 84/100 et 72/100 correctes, même favorablement réparties entre classes. La précision observée du pool exhaustif n'est que 42,222 et 41,828 %. Les précisions minimales possibles sur toute la frontière, 67,172 et 58,527 %, exigent de récupérer toutes les réparations. La sélection uniforme du pool a une espérance de variation négative (même avant coût ou rendement, qui ne sont pas étudiés).

| Gate / fenêtre | Sélections | Réparations réalisées | Minimum nécessaire à cette couverture | BA max même oracle à cette couverture |
|---|---:|---:|---:|---:|
| 2019AugSep TOP1 | 3 | 2 | impossible | 55,305 % |
| 2019AugSep GATE-SIGN | 0 | 0 | impossible | 55,087 % |
| 2019AugSep GATE-MASS | 96 | 38 | 82 | 61,901 % |
| 2019AugSep GATE-TYPE | 48 | 20 | impossible | 58,580 % |
| 2019AugSep GATE-JOINT | 38 | 12 | impossible | 57,852 % |
| 2019AugSep GATE-LAG | 35 | 10 | impossible | 57,634 % |
| 2019NovDec TOP1 | 4 | 4 | impossible | 57,174 % |
| 2019NovDec GATE-SIGN | 0 | 0 | impossible | 56,891 % |
| 2019NovDec GATE-MASS | 97 | 35 | 71 | 63,705 % |
| 2019NovDec GATE-TYPE | 45 | 22 | 45 | 60,074 % |
| 2019NovDec GATE-JOINT | 36 | 15 | impossible | 59,437 % |
| 2019NovDec GATE-LAG | 44 | 26 | 44 | 60,003 % |

Les cellules conjointes sont donc trop peu actives, même en supposant qu'elles ne se trompent jamais (38 et 36 décisions). La masse seule agit suffisamment souvent mais reste loin des 82/71 réparations requises (38/35 réelles). Le témoin retardé dans le second lot agit exactement 44 fois, il lui faudrait les 44 correctes (26 observées, 18 dommages). La frontière est un budget théorique optimal, pas un mode d'emploi pour sélectionner les cas ; elle indique le critère à examiner sur un nouvel entraînement, sans réduire la couverture ni retoucher les seuils DEV. Aucun 60 % confirmé.
