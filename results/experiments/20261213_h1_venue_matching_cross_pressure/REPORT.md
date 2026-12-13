# H1 · Le croisement se raréfie sur deux places synchronisées

Même origine, même UTC, BTC/USD Bitstamp et BTC/USDT Binance, sans correction de devise. La coupure par croisement exige plus que des signes différents à la même heure.

| Cibles | Origines communes | Croisements / blocs espacés | Premier désaccord synchrone | Croisement après retard artificiel de Binance | Plafond de correction du croisement |
|---|---:|---:|---:|---:|---:|
| 2020 | 8 665 | 112 / 20 | 2 750 | 4 737 | **57,391 %** |
| 2021 | 8 687 | 36 / 6 | 1 274 | 4 207 | **54,083 %** |

Le décalage d’une heure provoque **42×** et **117×** plus de fermetures. Aucune fermeture réelle ne disparaît dès l’instant suivant dans sa fenêtre, contre 2 357 et 2 080 fermetures retardées respectivement. Les repères annuels complets sont 56,830 % et 53,807 %. Les plafonds supposent que les 49 et 24 erreurs accessibles sont toutes réparées, sans casse, et gardent les autres origines sous CUT : ce ne sont pas des scores. Le découpage est très sensible à l’alignement et manque de couverture pour atteindre 60 % seul. Aucun fit, preuve de synchronisation à la réception ni donnée réservée. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Agrégats](metrics.json).