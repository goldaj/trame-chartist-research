# H+1 · REST BitMEX : refus 403 sur la tranche historique

[Protocole](PROTOCOL.md) gelé avant exécution. Une requête, 7,64 s, **HTTP 403**, 919 octets de page HTML d’erreur et aucune cotation JSON, contrairement à l’autre route où la requête avait expiré. Aucun élément ne permet d’attribuer ce refus à l’âge des données ou de conclure que l’historique manque. La voie REST testée n'apporte pas de réception indépendante. Aucun score, aucune réserve, aucun nouvel appel automatique identique.

Commande utilisée : 
```sh
curl --silent --show-error --max-time 12 --max-filesize 262144 --get 'https://www.bitmex.com/api/v1/quote' --data-urlencode symbol=XBTUSD --data-urlencode count=100 --data-urlencode startTime=2016-11-08T11:55:00.000Z --data-urlencode endTime=2016-11-08T12:05:00.000Z --output /tmp/trame-bitmex-20161108-1155.json --write-out 'http=%{http_code} bytes=%{size_download}\n'
```
Prochain effort : chercher une archive d’époque avec champs événement et réception de provenance documentée, pas un nouveau client pour la même route refusée.
