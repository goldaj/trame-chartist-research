# WORLD — Écart d’horloges Bitstamp/Tardis et tolérance du volume

Trois fichiers historiques revérifiés par SHA-256. Dans les 69 heures intérieures, mesurer local_timestamp du collecteur moins timestamp de marché ; ce n’est ni une mesure étalonnée de transit ni une mesure de la réception TRAME.

| Date | Trades dans les fenêtres | Médiane | P99 | Max. | Trades dernière seconde |
|---|---:|---:|---:|---:|---:|
| 1 juillet 2019 | 47 743 | 39,02 ms | 67,87 ms | 552,50 ms | 19 |
| 1 mars 2020 | 16 066 | 71,20 ms | 117,29 ms | 1 286,79 ms | 2 |
| 1 mai 2021 | 22 497 | 58,68 ms | 142,45 ms | 570,53 ms | 0 |

Il n’y a que **21 transactions dans la dernière seconde** de ces heures et une seule dans les 100 dernières millisecondes. Malgré un écart maximal supérieur à une seconde sur un autre endroit de l’échantillon, aucun de ces cas ne manque à la clôture du point de vue du collecteur. Le contrôle 0/+1/+5 s renseigne donc peu sur des frontières très chargées ; mesurer d’autres dates auditables avant de certifier la réception. Ne pas traiter le maximum du lot comme un plafond de latence.

Le rapprochement de volume du premier jour passe de **19/23 exacts à 23/23** à la tolérance absolue d’une unité de 0,00000001 BTC. Total des trois dates : 64/69 exacts et 69/69 à cette tolérance. Ce constat est compatible avec un petit écart de précision mais ne prouve pas sa cause. Le [test de borne Bitstamp](../20261215_world_bitstamp_ohlc_end/REPORT.md) et la [fixture des seuils de volume](../20261215_gram_volume_quantization_certificate/REPORT.md) restent nécessaires pour déterminer ce qu’un token peut employer.

[Protocole avant audit](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Aucun prix, volume individuel, score ou mise à jour du bot.
