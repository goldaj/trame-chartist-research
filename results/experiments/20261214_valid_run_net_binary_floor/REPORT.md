# VALID · Sans zéros, la série de trois ne peut contredire le net qu’au onzième pas

| Longueur de série | Net nul, alphabet ±1 | Net opposé, alphabet ±1 |
|---|---:|---:|
| 2 | Impossible | Impossible |
| 3 | 8 | 11 |
| 4 | 10 | 11 |

Contrairement au [cas ternaire](../20261214_gram_run_handoff_timeout_minimum/REPORT.md), séparer des signes + dans un préfixe binaire exige un signe −, qui retire un point de net. Avant la clôture −, m séparateurs négatifs offrent m+1 blocs de +, longs au plus k−1. Le net maximal du préfixe vaut donc (k−2)m+k−1. Il faut atteindre k pour annuler et k+1 pour inverser, puis ajouter les k pas négatifs finaux. Pour k=2, le préfixe alterné ne peut jamais atteindre ces valeurs. Pour k≥3, les séparateurs simples et des blocs positifs de taille au plus k−1 réalisent les seuils.

Énumération indépendante : **32 766 mots** de longueur ≤14 pour chacune des valeurs k, symétrie des signes vérifiée. Ces seuils sont des conditions de possibilité, pas des fréquences ni des recommandations pour le timeout BTC. Aucun score. `node run.js` · [Protocole](PROTOCOL.md) · [Métriques](metrics.json).