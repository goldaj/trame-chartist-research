# D1-254 TAPEPAIR — un deuxième bloc comparable, un trou

[Protocole](../../../research/s3r_d1/PROTOCOL_254_TAPEPAIR.md) · [Code](../../../research/s3r_d1/tapepair_d1_254.py) · [Mesures](metrics.json)

14 novembre 2019, 18–24 h UTC : 5 882 transactions Bitfinex BTCUSD, 245 199 octets, et 56 130 agrégats Binance BTCUSDT. Six heures valides. Signes concordants sur 2/6 heures synchrones, contre 3/5 avec Binance retardé d'une heure ; mêmes résultats avec une seconde de marge. Cumul descriptif avec le pilote : 6/12 alignées. Rien ne permet d’attribuer un avantage au témoin retardé sur cinq heures. Aucune notion d’heure de réception.

12 décembre : erreur réseau consignée, une seule requête, date non remplacée. Relecture sans accès réseau identique. Ce lot ne lit aucune cible et n’entraîne rien ; couverture trop petite pour inférer un effet. Rejouer : `PYTHONPATH="$PWD/deps:$PWD" python -m research.s3r_d1.tapepair_d1_254 --out out/d1-254`.
