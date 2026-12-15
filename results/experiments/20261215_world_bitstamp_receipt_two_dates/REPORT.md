# WORLD — Réception Bitstamp : les cours répliquent, les volumes se rapprochent

Réplication sur deux premières journées de mois choisies avant téléchargement, sans identifiant ni fichier de réserve. Le rapprochement compare les bougies reconstruites depuis les transactions captées par Tardis aux mêmes heures du panel Bitstamp de TRAME.

| Jour | Transactions du fichier | Heures UTC intérieures | OHLC exact | OHLCV exact | Volume à une unité décimale près |
|---|---:|---:|---:|---:|---:|
| 1 mars 2020 | 16 618 | 23 | 23 | 23 | 23 |
| 1 mai 2021 | 23 253 | 23 | 23 | 22 | 23 |

Le seul volume non exact sur ces deux journées rentre dans la tolérance **préfixée** de 0,00000001 BTC. Cela n’attribue pas la différence à un fournisseur et ne tranche pas les quatre volumes non exacts du [premier essai, 2019](../20261215_world_bitstamp_receipt_first_panel/REPORT.md), où cette tolérance n’a pas encore été mesurée. Au total des trois dates, **69/69 OHLC exacts et 64/69 OHLCV exacts**. Aucune transaction de ces fenêtres intérieures n’arrive après sa frontière dans les fichiers étudiés, et les agrégats observés sont identiques aux gardes 0, +1 et +5 s.

Le test est limité à trois dates et à l’horloge de réception d’un collecteur externe. Il n’atteste ni la réception dans TRAME ni les labels à minuit, et ne valide pas toute la fenêtre d’entraînement. C’est en revanche un lot utilisable pour un contrôle de reproductibilité des tokens dépendant de l’OHLC, en qualifiant séparément les volumes. Aucune donnée brute publiée, pas de score marché. [Protocole avant appels](PROTOCOL.md) · [Code](check.py) · [Agrégats et empreintes](metrics.json).
