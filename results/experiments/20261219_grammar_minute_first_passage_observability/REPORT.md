# Les sous-bougies rendent observable le premier passage
[Protocole](PROTOCOL.md) · [Code](gate.py) · [Agrégats et empreintes](aggregate.json). BTC/USDT au comptant, [archives Binance minute](https://github.com/binance/binance-public-data), novembre et décembre 2019. 1 458 heures complètes sur 1 464 possibles ; six heures de novembre manquent d'au moins une minute. Même cohorte pour les quatre grilles.

| Seuil de part et d'autre de l’ouverture | Ambiguïtés à 60 min | à 30 min | à 5 min | à 1 min |
|---|---:|---:|---:|---:|
| 20 pb | 426 | 261 | 39 | 2 |
| 40 pb | 134 | 72 | 9 | 0 |

À ±20 pb, **29,22 %** des heures ne permettent pas de trancher avec l'OHLC horaire seul. Les sous-bougies de 5 min ramènent la part indécidable à **2,67 %** et résolvent **387 des 426** ambiguïtés initiales (90,85 %). Les minutes en laissent **2**. À ±40 pb, aucune ambiguïté ne subsiste à la minute dans ce lot. Le classement « aucun seuil atteint » reste exactement inchangé (137 à ±20 pb, 660 à ±40 pb) et aucun sens déjà identifiable n'a été contredit par un raffinement. Le témoin à contenu constant est l'enveloppe des mêmes sous-bougies ; c'est l’ordre qui manque.

**Utilité concrète :** pour encoder le sens du premier franchissement d’une heure close, cinq minutes suffisent le plus souvent sur cet échantillon, mais pas partout. Garder un token « ordre inconnu » ou lire la minute au besoin, sans inventer quand elle reste ambigüe. Ce n'est pas le score du prochain token, ni une performance BTC/USD, ni une fréquence générale valable sur tous les régimes. L’heure de réception historique n’a pas été vérifiée. Aucune réserve.

Rejeu : `python gate.py DOSSIER_DES_DEUX_ZIP_ET_CHECKSUM`, deux sorties égales ; six cas synthétiques passent avant les archives.
