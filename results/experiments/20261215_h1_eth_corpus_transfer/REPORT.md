# H+1 · Apprendre sur ETH ne suffit pas à mieux prévoir BTC

Sur les mêmes **8 676 heures TRAIN 2020**, comparer un petit modèle entraîné sur BTC, sur ETH, sur un mélange à taille égale et sur les deux actifs. Pour prévoir **BTC en 2021**, tous les bras reçoivent uniquement des données BTC, puis corrigent CUT au même seuil. Ce n'est pas une fusion des actifs à l'inférence.

| Apprentissage | Précision équilibrée sur BTC 2021 |
|---|---:|
| CUT seul | 53,81 % |
| BTC seul | 53,74 % |
| ETH seul | 53,81 % |
| ETH substitué à BTC sur 4 321 heures | 53,84 % |
| Les deux pour chaque heure, pondération commune | 53,75 % |

Le meilleur point corrige **60** erreurs et en crée **57** : +0,031 point face à CUT, IC95 % **−0,227 à +0,292** par semaines. Le Brier varie de moins de 0,00013. Pas d'avantage établi. Les directions ETH et BTC coïncident à **83,58 % dans l'apprentissage** : doubler les lignes ne double donc pas l'information indépendante, même si les fenêtres sont les mêmes. Cela n'écarte pas un apprentissage multi-actifs avec des marchés moins corrélés ou d'autres représentations.

Crypto spot, paires BTC/USD Bitstamp et ETH/USDT Binance, 8 759 origines BTC 2021. Retours relatifs à la variation totale de la fenêtre, dernière clôture t−1h ; trois heures ETH hors grille écartées. Tests d'échelle, d'horloge, de trou et de mutation du futur. SHA épinglés ; pas de données ETH 2021 ni de réserve. Rejeu `python check.py <racine archive Bitstamp> <prédictions CUT> <archives ETH 2020>`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Métriques](metrics.json).