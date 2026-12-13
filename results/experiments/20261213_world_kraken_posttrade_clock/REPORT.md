# WORLD · Kraken PostTrade répond sur 2021, mais les horloges coïncident

[Protocole](PROTOCOL.md) gelé avant exécution. Une requête BTC/USD entre 00:00 et 00:10 UTC le 1er juillet 2021, limite 20 : HTTP 200, 9 488 octets, 20 exécutions toutes dans la fenêtre. Horodatages d’exécution distincts, ordre vérifié. Les champs `trade_ts` et `publication_ts` existent mais sont **strictement égaux dans les 20 cas** à la précision reçue. Min, médiane et max de leur différence : 0 ns. Les données ne prouvent donc ni latence nulle, ni deuxième horloge exploitable sur ce lot, ni réception côté client. Il faut distinguer égalité de représentation, valeur de service renseignée rétroactivement et véritable mesure : aucune de ces explications n'est confirmée.

```sh
curl --silent --show-error --max-time 12 --max-filesize 262144 --get 'https://api.kraken.com/0/public/PostTrade' --data-urlencode 'symbol=BTC/USD' --data-urlencode 'from_ts=2021-07-01T00:00:00Z' --data-urlencode 'to_ts=2021-07-01T00:10:00Z' --data-urlencode count=20 -o /tmp/trame-kraken-posttrade-old.json --write-out 'http=%{http_code} bytes=%{size_download}\n'
python check.py /tmp/trame-kraken-posttrade-old.json
```

Le compte atteint la limite, ce n'est pas la totalité des 10 min. N'utiliser la voie que pour vérifier le schéma et l'accès ciblé à des exécutions antérieures à 2022 ; ne pas déduire un flux de carnet. Pour décider si l'horloge est distincte, vérifier une autre date **pré-2022** ou une explication d'archive de Kraken, puis comparer à une réception historique externe si elle existe. Pas de prix ni d'horodatages par cas publiés, réserve fermée, aucun score.
