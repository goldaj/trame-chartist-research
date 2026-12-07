# D1-271 KRAKENPAGE — la bande historique signée est accessible par page

[Protocole](../../../research/s3r_d1/PROTOCOL_271_KRAKENPAGE.md) · [Code](../../../research/s3r_d1/krakenpage_d1_271.py) · [Mesures](metrics.json)

[FAQ source Kraken](https://support.kraken.com/articles/advanced-api-faq). Une requête BTC/USD le 17 janvier 2019 à 18 h UTC, 66 825 octets, 1 000 transactions dont 432 b et 568 s, identifiants uniques. Dernière transaction à +5 549 secondes (~92,5 min), une page pleine ; l’étendue n’est pas assimilée à tout le bloc recherché. Aucun appel de pagination. Relecture identique.

La [grosse archive découpée](https://support.kraken.com/articles/360047543791-downloadable-historical-market-data-time-and-sales-) n’a pas été téléchargée et inclut les dates réservées. Avant toute collecte, chiffrer le nombre de requêtes et la couverture quotidienne utile, ou trouver une archive finissant avant 2022. Aucun fit ni prédiction, et aucune inférence économique à partir de la répartition des signes de cette page.

Rejouer en cache : `PYTHONPATH="$PWD/deps:$PWD" python -m research.s3r_d1.krakenpage_d1_271 --out out/d1-271`.
