# La courbure de la confiance de TWIN ne corrige pas TWIN
Sur **731 jours 2020–21**, **51,583 %** pour la trajectoire à courbure, **53,541 %** pour le contexte linéaire et **56,317 % TWIN**. Écart **−4,734 points** (IC95 % par blocs [−8,746 ; −0,828]). La courbure corrige 92 décisions mais en détériore 125. Les six prévisions précédentes sont causales, mais ce sont des sorties du même modèle, pas un deuxième capteur.

| Année | TWIN | Contexte+pente | Courbure | Courbure permutée, réajustée | Permutée à tête fixe |
|---|---:|---:|---:|---:|---:|
| 2020 | 56,652 | 54,420 | 50,220 | 52,827 | 52,221 |
| 2021 | 55,698 | 51,873 | 52,394 | 53,170 | 48,597 |

Le signe de l'écart réel−permutation à tête fixe change selon l'année, et la permutation réajustée fait mieux les deux années. Le Brier de la courbure recule en qualité au total (0,247339 contre 0,246579). Cet échec vise l'ordre de la marge à tête comparable, pas tous les modèles temporels. La différence ne justifie ni ajuster d'autres longueurs sur ces mêmes labels ni reclasser cette source comme indépendante. Aucune promotion.

1 095 jours TRAIN 2017–19, deux lectures identiques, aucun prix ni prévision par date publié, réserve fermée. [Protocole](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json).
