# D1-248 TWOSIDESOURCE : la deuxième place fournit une minute de transactions signées

[Protocole](../../../research/s3r_d1/PROTOCOL_248_TWOSIDESOURCE.md) gelé à `67348e174078eb0eac4641898a1171c2a4827156` ; une requête publique sans clé vers [Bitfinex tBTCUSD v2](https://docs.bitfinex.com/reference/rest-public-trades), 10 octobre 2019 de 18 h 00 à 18 h 01 UTC. 1 490 octets, **33 transactions** dont deux de signe achat et 31 de signe vente selon la signification officielle de `AMOUNT`. 11 égalités temporelles, aucune inversion ni ID dupliqué. Bornes et schéma conformes, limite de 1 000 loin d'être atteinte ; cela ne prouve pas l'exhaustivité externe ni un effet de prédiction.

FLOW-D1 peut viser une pression d'exécution concordante entre plateformes, avec marge de cut horloge, même témoin privé du signe et seuil de 5 % de désaccord pondéré en TRAIN avant tout score. Cette minute ne suffit pas pour qualifier une journée ; aucun label n'a été lu. BTC/USD Bitfinex et BTC/USDT Binance doivent être comparés par déséquilibres relatifs, pas en mélangeant directement les notionnels.

`python -m research.s3r_d1.twosidesource_d1_248 --out daily248` ; deux replays de la réponse épinglée. Aucun prix, événement, fit ou réserve ouverte.
