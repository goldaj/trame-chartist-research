# Ratio mark/index : couverture technique, pas de fraîcheur par champ

[Protocole](PROTOCOL.md) · [Code](check.py). Deux fichiers gratuits Tardis, Binance USD-M BTCUSDT, derivative_ticker. HTTP 200 après une redirection pour chacun, gzip complet, deux exécutions identiques.

| Jour UTC | Messages | Ratio manquant dans le message | Heure de la place hors jour | Origines couvertes à la réception | Choix anticipés avec l’horloge de la place |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1er janvier 2021 | 183 449 | 2 | 0 | 24/24 | 1/24 |
| 1er septembre 2021 | 204 943 | 1 | 1 | 24/24 | 1/24 |

Zéro ratio présent avec prix non positifs, doublon exact, timestamp de réception en dehors du jour ou inférieur à celui de la place. Pas d’égalité des deux horloges observée ; l’absence d’égalité ne prouve pas l’absence de substitutions non déclarées. Une ligne de septembre dont le timestamp de la place était hors du jour a été exclue des deux sélections. Sur les messages admissibles, **237 208 transitions sur 388 389 (61,07 %)** conservent exactement les deux champs mark et index : un nouveau message n’atteste pas le renouvellement des deux valeurs.

La couverture de réception chez le collecteur passe le seuil technique (**48/48**), mais deux observations seraient anticipées si on prenait l’horloge de la place. Ni la fraîcheur propre à chaque champ, ni la réception dans TRAME ne sont établies. Ne pas substituer ce ratio aux bougies de prime. Deux jours gratuits de début de mois, non représentatifs ; aucun backtest ni accès à la réserve.

Entrées `.../v1/binance-futures/derivative_ticker/2021/{01,09}/01/BTCUSDT.csv.gz` sur datasets.tardis.dev, sauvegardées en 01.csv.gz et 09.csv.gz, puis `python check.py <dossier>`. SHA-256 :
- `dde3fe634c4f8d1bf5984aaeaaed30b701e0b4468b559e650add6c17cd189a1a`
- `2f51e5b938888c01426c103993601426eb0621e5afbb5ab799535a9d1fe761dd`

Seuls les agrégats sont publiés.
