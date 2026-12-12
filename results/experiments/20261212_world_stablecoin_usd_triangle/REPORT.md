# Triangle stablecoins : plus proche en valeur, pas en catégorie

[Protocole](PROTOCOL.md) · [Code](check.py). Deux fichiers Bitstamp [qualifiés par VALID](../20261212_valid_bitstamp_usd_stablecoin_anchor/REPORT.md) et l'archive Binance USDC/USDT de [H1](../20261212_h1_stablecoin_two_regime_pilot/REPORT.md), trois SHA strictement vérifiés. [13 décembre, 16 décembre) 2021 UTC : 70 heures communes et **67** avec témoin retardé disponible. En bandes ±5 points de base, la paire directe n'est hors de la bande centrale que sur **3/67** heures : un prédicteur trivial qui dirait toujours « dans la bande » concorderait sur 64/67, donc prudence sur le pourcentage brut d'accord.

| Reconstruction | Accord de bande sur 67 h | Écart absolu médian (p.b.) | 90e centile (p.b.) |
|---|---:|---:|---:|
| USDC/USD ÷ USDT/USD, simultané par heure | 49 | 2,20 | 9,90 |
| Même rapport avec une heure de retard | 49 | 2,00 | 9,60 |
| USDC/USD seul, sans division | 60 | 5,00 | 8,90 |

Le ratio réduit l'erreur médiane par rapport à USDC/USD seul, mais ne bat pas le rapport d'une heure plus tôt ni le témoin de bande centrale. Le lot n'établit pas le transfert minute à minute d'un signal : prix de clôture d'instants différents entre places, spreads, volumes et jours particuliers. Garder source et numéraire séparés. Pas de BTC/fit, ni prix brut ou arbitrage inféré.

`python check.py <cache Bitstamp> <ZIP Binance USDCUSDT>`. Statistiques issues de données Bitstamp et [Binance Vision](https://github.com/binance/binance-public-data/blob/master/README.md), recherche non commerciale, CC BY-NC-SA 4.0 pour les agrégats dérivés de Binance, [conditions](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md). Pas de réserve lue.
