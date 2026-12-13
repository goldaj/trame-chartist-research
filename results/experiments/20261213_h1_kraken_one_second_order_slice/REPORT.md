# H+1 · Une seconde d’ordres Kraken exploitable pour des comptes, pas pour l’ordre fin

[Protocole](PROTOCOL.md) préalable. HTTP 200, 78 445 octets en 10,52 s. **153 événements distincts** dans la première seconde UTC du 1er juillet 2021, borne exclue, pas de continuation ni de duplication détectée. Les 30 identifiants de la [première requête](../20261213_h1_kraken_inverse_order_events/REPORT.md) se retrouvent dans le lot (comparaison privée, aucun identifiant publié).

| Événement | Nombre |
|---|---:|
| Placement | 44 |
| Mise à jour | 71 |
| Annulation | 37 |
| Modification rejetée | 1 |

**103** millisecondes distinctes, **13** timestamps avec plusieurs types ; une inversion locale de **6 ms** dans l'ordre de retour, malgré `sort=asc`. L'assertion de monotonie a donc échoué. Les contrôles hors réseau sur ce même fichier ont vérifié le nombre, les bornes, le recouvrement et mesuré l'inversion. L'ordre des événements de même timestamp et la réception client restent inconnus. Des **comptes par tranches complètes** peuvent être étudiés ; pas de décision directionnelle qui dépendrait de l’ordre exact ou de la première page, ni reconstitution du carnet sans état initial.

```sh
curl --silent --show-error --max-time 12 --max-filesize 262144 --get 'https://futures.kraken.com/api/history/v3/market/PI_XBTUSD/orders' --data-urlencode since=1625097600000 --data-urlencode before=1625097601000 --data-urlencode sort=asc --data-urlencode count=500 -o /tmp/trame-kraken-inverse-202107-one-second.json --write-out 'http=%{http_code} bytes=%{size_download}\n'
python check.py /tmp/trame-kraken-inverse-202107-one-second.json /tmp/trame-kraken-inverse-202107-orders.json
```

Une seconde complète selon l’API n’est pas une preuve de couverture générale. Suite utile : échantillons de secondes entières choisis avant les labels, mesurer stabilité et coût avant tout rapprochement avec CUT. Aucun prix, taille, cas ou score publié, aucun nouvel appel automatique identique, aucune réserve.
