# Horloge du flux d’options BTC Deribit : trois journées admissibles

[Protocole](PROTOCOL.md) · [Code](check.py) · [Fournisseur et couverture](https://docs.tardis.dev/historical-data-details/deribit) · [Schéma](https://docs.tardis.dev/downloadable-csv-files/data-types). Réception Tardis, pas heure de mise à disposition du fichier historique.

| Journée UTC | Exécutions BTC | Heures avec puts ET calls | SHA-256 du gzip |
|---|---:|---:|---|
| 2019-08-01 | 1 283 | 24 | 113080df6e601fb51570bdda8d4ac4c7bb50f739d70ede0e12c14f8429ce74b0 |
| 2020-03-01 | 1 850 | 24 | 78a06b8669e755d9d53cf108b60486eb05f2ea8eff5e7b613bdc25005ac08c1a |
| 2021-06-01 | 7 144 | 24 | 3f4640282880d82e68ca83c4235c964977fdb9ef0d819a69d6bbd8ecf0720d04 |

Au total **10 277 exécutions** contrôlées, zéro doublon (symbole/identifiant), zéro réception antérieure à l'heure bourse ou changement d'heure UTC entre les deux horloges. Conserver quand même `local_timestamp` et tester les paquets reçus juste avant une frontière ; aucun résultat n'établit la couverture continue inter-mois. Trois jours ne signifient pas 72 blocs indépendants.

Piste différente du DVOL : distinguer pression d'exécution par classe (call/put et horizon) du témoin activité non signée, du temps restant et du spot. Le sens initiateur ne mesure ni position des dealers ni protection. Éviter de mélanger notionnel spot, unités des contrats et prime. Pas de score ni cible lue ici ; données brutes non redistribuées selon les [conditions du fournisseur](https://docs.tardis.dev/legal/terms-of-service). Rejeu : `python results/experiments/20261212_h1_deribit_option_trades/check.py` (sans argument, ne sauvegarde aucun prix).