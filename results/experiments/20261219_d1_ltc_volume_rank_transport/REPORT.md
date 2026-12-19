# LTC/USD : le volume courant bat les témoins en moyenne, pas au seuil retenu

[Protocole](PROTOCOL.md) · [Code](check.py). Les deux requêtes natives Bitstamp sont passées, 365 jours sur 365 en 2018 et 2019, aucun trou ni doublon. Les variantes partagent 334 origines d’entraînement et 364 de test, dont 179 hausses. Deux exécutions identiques. Une seule cible : LTC/USD J+1, pas le BTC.

| Modèle | Balanced accuracy 2019 | S1 | S2 | Différence primaire − témoin, borne unilatérale 95 % (points) |
| --- | ---: | ---: | ---: | ---: |
| Signe + volume courant | **53,94 %** | 50,80 % | 56,84 % | — |
| Signe + volume de sept jours plus tôt | 50,00 % | 50,00 % | 50,00 % | +1,19 |
| Signe + amplitude du rendement | 51,23 % | 50,66 % | 52,94 % | **−0,51** |
| Dernier signe seul | 46,42 % | 45,48 % | 46,35 % | +2,51 |

Face à l’amplitude, 48 décisions changées : 29 réparations et 19 détériorations. Face au volume ancien : 81 décisions, 47 réparations et 34 détériorations. Face au signe : 261 décisions, 145 réparations et 116 détériorations. L’écart au témoin d’amplitude est de +2,71 points sur l’année, mais beaucoup plus faible au premier semestre (+0,14 point) et la borne basse reste négative. **Pas de promotion**, conformément à la règle fixée. Aucun score de BTC, rendement en argent, ni accès à la réserve.

Reproduction : `https://www.bitstamp.net/api/v2/ohlc/ltcusd/?step=86400&limit=365` avec `start` au 1er janvier UTC et `end` à la dernière seconde de l’année, puis `OPENBLAS_NUM_THREADS=1 python check.py <dossier>` sur `2018.json` et `2019.json`. SHA-256 respectives `b03e8d4bdd99d22697aa961dd63fd4ff8156dd0fe8614d8385c64b5358d5221f`, `bec4d98607a3ffd42b920518c02920d62e389dea34a85108871807ab4f8107bf`. L’heure de réception passée n’est pas attestée ; classement exploratoire après clôtures.
