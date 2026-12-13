# Première sortie : conserver les records plutôt que tous les paquets

L'enveloppe ne garde qu'un paquet lorsqu'il établit un nouveau plus haut ou plus bas dans la fenêtre. Elle restitue exactement le premier franchissement et ses côtés possibles pour des barrières fixes : avant le premier franchissement aucun paquet ne touche une barrière ; chaque côté qui la touche dans ce premier paquet constitue donc nécessairement un nouveau record. Conserver les deux côtés du même paquet laisse la cause ambiguë quand c'est nécessaire. L'enveloppe reste causale à la clôture du paquet, et sa construction ne requiert pas de connaître sa longueur finale.

| Binance spot BTC/USDT | Paquets 1 ms | Conservés | Part conservée | Requêtes identiques |
|---|---:|---:|---:|---:|
| 1er novembre 2021 | 924 449 | 20 818 | 2,25 % | 1 148/1 148 |
| 15 novembre 2021 | 787 299 | 17 078 | 2,17 % | 1 148/1 148 |

Au total : **2 296/2 296** requêtes réelles identiques, et **61 440** requêtes synthétiques sur tous les couples de barrières et 4 096 trajectoires. Les contrôles de préfixe et les ZIP épinglés passent. Ce n'est pas une compression en octets ni une reconstruction des autres informations des transactions.

**Les heures des extrêmes globaux ne suffisent pas.** La fixture oppose deux trajets de mêmes OHLC et mêmes instants du maximum/minimum, mais le premier seuil touché est de sens contraire. À 1 pb, lorsque les deux côtés sont touchés dans la fenêtre, remplacer la première sortie par l'ordre des deux extrêmes globaux inverse le résultat **102/238 (42,9 %) et 57/203 (28,1 %)** sur les deux dates, soit **159/441**. Ce raccourci utilise en plus la fin de fenêtre : ce n'est pas un témoin causal. L'enveloppe peut servir à interroger plusieurs seuils sans reconstruire artificiellement l'ordre des bougies ; ni l'intérêt prédictif, ni la latence de réception, ni la compression d'autres grammaires n'ont été testés. Pour un seuil changeant pendant la fenêtre ou une remise à zéro après un premier franchissement, l'enveloppe initiale ne constitue pas un certificat.

[Protocole](./PROTOCOL.md), [script](./check.py), [résultats agrégés et empreintes](./metrics.json). Rejeu : `python check.py BTCUSDT-trades-2021-11-01.zip BTCUSDT-trades-2021-11-15.zip`. Aucun prix ou résultat par fenêtre ni donnée de réserve.
