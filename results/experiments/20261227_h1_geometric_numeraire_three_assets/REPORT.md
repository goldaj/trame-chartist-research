# Numéraire géométrique H+1 avec ETH, LTC et BTC

[Protocole](PROTOCOL.md) épinglé `211e0dabf97c242b2d2f7668d4b14e735bd2d097`. 1452 TRAIN,1448 TEST ; 21 ajustements USD +3 cibles relatives séparées. 12 archives natives Bitstamp 2019 SHA-256, deux sorties identiques (SHA-256 `6649f8fbb52b3a8ca094ba5cc4851dc0330960db1fb8e147eb42ed64be9af039`), fixture invariance d'échelle et permutation exactes. Pas de donnée brute, cible USD inchangée, réserve fermée.

| Actif | LAST | LAST-REL | REL-ONLY | LAST-MARKET | LAST-RANK | LAST-REL-LAG | LAST-REL-MARKET |
|---|---:|---:|---:|---:|---:|---:|---:|
| BTC | 57,261 | 57,261 | 51,993 | 57,261 | 57,261 | 57,261 | 57,261 |
| LTC | 53,545 | 53,902 | 53,902 | 53,545 | 54,707 | 53,545 | 53,902 |
| ETH | 55,261 | 55,261 | 52,207 | 55,261 | 55,261 | 55,261 | 55,261 |

BA en %. **BTC** : signe relatif différent du signe USD sur684/1448 heures, différent du statut rang≥1 sur259. Malgré cela, cinq raffinements LAST-REL/MARKET/RANK/REL-LAG/REL-MARKET exactement LAST57,261 %, REL-ONLY51,993 % (304 réparations/380 dommages, borne−8,073 pp). **ETH** : 534 discordances, mêmes cinq raffinements exactement LAST55,261 %, REL-ONLY52,207 %. **LTC** : LAST-RANK54,707 vs LAST53,545, borne−0,481 ; LAST-REL53,902, borne−1,598, 201 réparations/194 dommages. Aucun gain robuste.

| Cible relative séparée | BA signe relatif seul % | Labels différents de la cible USD |
|---|---:|---:|
| BTC | 56,434 | 684/1448 |
| LTC | 57,409 | 396/1448 |
| ETH | 58,982 | 532/1448 |

ETH relatif58,982 % n'est pas une amélioration de direction USD55,261 % : 532 labels différents, pas de validation sur autre fenêtre. Le changement de numéraire offre une cible différente, plus prévisible en brut pour ETH et LTC ici ; ne jamais mélanger avec objectif BTC/USD. Même constat que J+1 : relative ne fournit pas de gain directionnel robuste en tant qu'entrée. Latence de réception non attestée, recherche individuelle non commerciale, aucune promotion. [Code](runner.py) · [Métriques](METRICS.json).