# H+1 · Un flux borné d’événements d’ordres Kraken est accessible en 2021

[Protocole](PROTOCOL.md) préalable. Une requête, **HTTP 200**, 14 205 octets et 30 événements publics PI_XBTUSD, tous dans la fenêtre 2021 demandée. Elle atteint la limite, avec continuation : les 30 lignes couvrent seulement **263 ms** entre premier et dernier événement. La présence d'un endpoint qui répond n'implique donc pas la disponibilité d’un historique horaire complet à budget comparable.

- **15** placements, **9** mises à jour, **6** annulations ; **22** horodatages distincts (trois avec des types différents au même milliseconde).
- L’événement et l’heure de création d'ordre coïncident pour les 15 placements. Pour les six annulations, l'événement succède à la valeur intérieure `order.timestamp` de **280 à 2 741 ms**. Cet écart décrit deux champs logiques du moteur et **n’est pas** une mesure de transport ou de réception.
- Pas de snapshot initial ni de séquence exhaustive qualifiée. Une tranche n’est donc pas un carnet reconstruit, même avec des identifiants d'ordres. Une expérience ultérieure peut qualifier un rythme de placements/annulations par échantillonnage explicite avant origine ; conserver aussi un témoin de volume total et vérifier que les ex æquo de timestamp ne décident pas le token. Ne pas extrapoler à toute l'heure à partir de la première page.

```sh
curl --silent --show-error --max-time 12 --max-filesize 262144 --get 'https://futures.kraken.com/api/history/v3/market/PI_XBTUSD/orders' --data-urlencode since=1625097600000 --data-urlencode before=1625098200000 --data-urlencode sort=asc --data-urlencode count=30 -o /tmp/trame-kraken-inverse-202107-orders.json --write-out 'http=%{http_code} bytes=%{size_download}\n'
python check.py /tmp/trame-kraken-inverse-202107-orders.json
```

Source publique passive distincte des bougies Bitstamp ; l'orthogonalité prédictive reste à tester. Aucun identifiant, prix, taille ou prévision individuelle publié, aucun fit, aucun ordre, réserve fermée.
