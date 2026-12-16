# VALID · Le gain de prévision d’amplitude traverse deux places BTC

| Classe d’amplitude exacte | Bitstamp nov. 2020 | Bitstamp nov. 2021 | Binance nov. 2020 | Binance nov. 2021 |
|---|---:|---:|---:|---:|
| Dernière amplitude de la cible | 24,37 % | 22,05 % | 26,29 % | 24,78 % |
| Contexte 24 h Bitstamp BTC/USD | 34,12 % | 30,69 % | 34,12 % | 32,28 % |
| Contexte 24 h Binance BTC/USDT | **35,75 %** | **30,84 %** | **35,89 %** | **32,42 %** |

Ces scores portent sur **les mêmes 677 et 694 heures**, avec 1 994 heures d’entraînement apparié sur novembre 2017–2019. Les quartiles cibles restent propres à chaque place. Les contextes 24 h battent la dernière amplitude de la cible même en rééchantillonnant par jour ; le gain est un effet de **mémoire d’amplitude**, pas une preuve d’une information économique indépendante de Binance. Le classement en log-perte est moins uniforme : sur la cible Bitstamp en 2021, le témoin « dernière amplitude Binance » a 1,38425, meilleur que le contexte Binance à 1,38643 malgré une exactitude plus faible. Les mois choisis sont les cinq archives gelées disponibles, pas un choix après score.

Aucun modèle de direction n’est utilisé. La comparaison inter-places réutilise les mêmes chocs et ne constitue pas un nouveau test indépendant sur le temps. [Protocole](PROTOCOL.md) · [Code](check.py) · [Scores et SHA des ZIP](results.json), commande `PYTHONPATH=. python check.py frozen_loader.py binance_archives`, avec les fichiers `BTCUSDT-1m-YYYY-11.zip` et leurs `.CHECKSUM`. Réserve fermée.
