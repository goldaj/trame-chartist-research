# H+1 · Market Analytics répond sans historique sur la fenêtre testée

[Protocole](PROTOCOL.md) gelé avant la requête ; 6,47 s, HTTP 200, 89 octets, aucune erreur applicative. Réponse : zéro timestamp, `rate` et `relativeRate` vides, `more=false` sur PI_XBTUSD, 1–3 juillet 2021 UTC, intervalle demandé 4 h. Le contrat existait à l'époque ; la réponse n'a donc pas été traitée comme un taux nul ni comme une preuve d’absence d’activité. Elle ne permet pas de dater la plus ancienne fenêtre exposée.

```sh
curl --silent --show-error --max-time 12 --max-filesize 262144 --get 'https://futures.kraken.com/api/charts/v1/analytics/PI_XBTUSD/funding' --data-urlencode since=1625097600 --data-urlencode to=1625270400 --data-urlencode interval=14400 -o /tmp/trame-kraken-inverse-202107-funding.json --write-out 'http=%{http_code} bytes=%{size_download}\n'
```

Le [ZIP a renvoyé 403](../20261213_h1_kraken_funding_zip_index/REPORT.md), cette route borne la date mais ne livre aucune ligne sur le lot. Ne pas étendre sans borne ni réessayer identique. Un corpus pré-2022 déjà qualifié ou une autre source licenciée avec horloge claire est nécessaire avant ajustement. Aucune valeur brute, aucun accès réserve, aucun score.
