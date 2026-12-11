# WORLD · Bitfinex BTC/USD : support intégral pour le transfert nominal J+1

Une requête publique bornée sur [le flux spot Bitfinex](https://docs.bitfinex.com/reference/rest-public-candles) a rendu **764 journées consécutives**, du 29 novembre 2019 au 31 décembre 2021. Contrôles : dates UTC uniques, forme OHLC cohérente, prix bas positifs, volumes non négatifs et borne haute inclusive à dernière milliseconde de 2021. Schéma harmonisé time,low,high,open,close,volume ; marché USD, pas USDT ni perpétuel.

**731/731** origines 2020–21 disposent des 31 dates jusqu'à t−3 jours. La qualification >500 est satisfaite, contrairement à [Binance](../20261211_valid_d1_nominal_crossvenue/REPORT.md), et complète [la tentative Coinbase](../20261211_world_d1_coinbase_2020_21/REPORT.md). La couverture n'est pas une performance. Préspécifier maintenant le transfert : modèle gelé Bitstamp USD TRAIN 2013–16, mêmes labels USD de Bitstamp et TWIN sur dates communes, variables et masque croisés dans les deux sens, aucune réestimation sur Bitfinex ni sur les dates évaluées. La même période n'est pas une validation indépendante temporelle.

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/world_d1_bitfinex_source.py) · [Empreintes et couverture](metrics.json). Prix conservés uniquement en cache privé et aucune réserve ouverte.
