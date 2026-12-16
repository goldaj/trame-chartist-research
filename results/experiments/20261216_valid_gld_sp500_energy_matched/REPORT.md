# VALID — À dates égales, la concentration ne se transfère pas de GLD au S&P 500
Intersection de 1 259 séances avant 2022, mêmes **452 cas TRAIN** et mêmes **251 puis 504 séances de test**, variables retardées et réponses intégrées après garde. Δ Brier ordinal de l’ajout de la concentration au ratio, plus bas = meilleur :

| Cible depuis source | 2019 | 2020–21 |
|---|---:|---:|
| S&P 500 depuis S&P 500 | +0,000506 | **−0,009772** |
| GLD depuis GLD | **−0,002674** | +0,000456 |
| S&P 500 depuis GLD | +0,002829 | +0,001478 |
| GLD depuis S&P 500 | +0,001778 | +0,002756 |

Les bras croisés dégradent le Brier sur les deux lots. La différence d'effet des bras natifs (S&P 500 moins GLD) en 2020–21 est **−0,01023**, intervalle descriptif de mois appariés **−0,01744 à −0,00296** ; en 2019, elle est incertaine (+0,00318, intervalle traversant zéro). Les calendriers et volumes d'entraînement identiques n'effacent pas la divergence : éviter un unique coefficient de concentration pour tous les actifs d'après ces seuls essais. Ce contrôle n'évalue pas l'intérêt d'ajouter la source croisée à une source native plutôt que de la remplacer. Aucun test de direction, valeur brute ni accès à la réserve.

[Protocole avant calcul](PROTOCOL.md) · [Code](check.py) · [Résultats complets](results.json).
