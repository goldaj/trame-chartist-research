# VALID — Les deux jambes ETH reviennent presque au même filtre qu’une comparaison directe

| Contrôle sur trois jambes Binance | 2020 | 2021 |
|---|---:|---:|
| Origines avec fenêtres complètes | 346 | 318 |
| Activations du filtre direct ETH/BTC et ETH/USDT | 123 | 118 |
| Activations de l’identité e < min(0,b) | 122 | 118 |
| Origines où les deux filtres diffèrent | 1 | 2 |
| Directions effectivement différentes | 1 | 0 |
| Direction équilibrée BTC du filtre direct | 57,257 % | 52,381 % |
| Direction équilibrée BTC de l’identité | 57,494 % | 52,381 % |

Lorsque BTC/USDT monte et ETH/USDT baisse, le second critère confirme mécaniquement le filtre dans les **29/29 et 30/30** cas de marché observés, comme [dans le contrôle synthétique](../20261216_gram_eth_two_quote_overlap/REPORT.md). Les résidus absolus de rendement sur 24 h ont des médianes de 1,39 et 1,26 pb ; quantiles 95 % à 4,95/4,85 pb. Les trois différences d'activation ne changent qu'une décision, un dégât 2020 évité par la règle algébrique, et aucun avantage en 2021. Ne pas compter les deux cotations comme deux confirmations indépendantes.

Mêmes dates de cible et support que [le pilote direct](../20261216_d1_eth_two_quotes_pressure_gate/REPORT.md), tri de bougies à clôtures passées, contrôle UTC et empreintes fournisseurs. Rejeu `PYTHONPATH=. python check.py pression.py racine_trame parent.py loader.py`. Pas d’arbitrage démontré par ces clôtures, aucun accès à la réserve.
