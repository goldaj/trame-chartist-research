# Huit journées de contrôle pour le bloc options Deribit

[Dates fixées avant collecte](PROTOCOL.md) · [Code](check.py) · [Source originale](https://docs.tardis.dev/historical-data-details/deribit) · [Schéma](https://docs.tardis.dev/downloadable-csv-files/data-types). Contrôle distinct des trois journées de découverte. Plan horaire : deux horizons, 1–7 dates UTC restantes et 8+. À chaque heure de réception des huit journées, au moins une exécution dans chaque horizon.

| Jour | Exécutions BTC | SHA-256 du gzip |
|---|---:|---|
| 2019-10-01 | 1 156 | 4361a3d735644b30df50ac7e9b9b55d7d3997032c1d9a23663527518388c4105 |
| 2019-12-01 | 1 228 | 180cc642dab5859e96add84186cc3abd21df8a07345a28f508809da285b12657 |
| 2020-04-01 | 2 263 | 6c69b2a33933a94157671874d44720692ab5ee32a09aff447eae726b22cf7fb7 |
| 2020-07-01 | 2 108 | 83f3af2733e513b4b775c0c52ae886d8408128bef3785fe731cc5ca1e2ee6f58 |
| 2020-10-01 | 2 758 | 81133d559aeb62015e19ddae6728d8b6948a86aafcb9e13f241c61334ddc2ed3 |
| 2021-02-01 | 6 259 | 353f9417c7a43e1a15309f760232d5f9b5f5a2a1e5de188008b23d83d5d6b29c |
| 2021-04-01 | 7 149 | 6bf25d1f7f57b481dcbf74cccc0f112c92c9f16b9cea04bb894aea1f6bcd63c0 |
| 2021-10-01 | 9 449 | e36dc0b88444c8d2125cb8af8325a013049b1add10d7603e612783cd77896fae |

**32 370 exécutions** au total, 854 901 octets compressés ; 835 écartées du découpage pour échéance du jour/passée. Aucun doublon identifiant/symbole ni ligne invalide dans cette collecte ; **une exécution** passe dans une autre heure en utilisant l'horloge de réception. Ne pas remplacer la réception par l'horloge bourse et ne pas remplir les jours non téléchargés. 192 heures ne constituent que huit blocs de jours, chacun un premier du mois. Aucune cible BTC n'a été lue. Données brutes gardées privées selon [les conditions Tardis](https://docs.tardis.dev/legal/terms-of-service).

Rejeu borné sans stockage : `timeout 60s python results/experiments/20261212_world_deribit_trades_extension/check.py`.