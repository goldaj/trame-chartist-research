# H+1 : synchronie sur un corpus plus ancien et une seconde venue

ETH/USD Kraken et BTC/USD Bitstamp, qualification des fenêtres sans interpolation. **25504 heures TRAIN 2017–19**, contre **8732** sur la fenêtre courte. 17428/17519 origines MONITOR communes 2020/21, repli CUT ailleurs. Même pas et même traitement dans les deux périodes ; aucun raccord de séries Binance à Kraken.

| Bras | 2020 | 2021 | 2020–21 | Corrigées / ajoutées | Borne à 5 % du gain (points) |
|---|---:|---:|---:|---:|---:|
| CUT | 56.819 % | 53.813 % | 55.305 % | 0 / 0 | 0.00 |
| 2019_separate | 56.413 % | 53.443 % | 54.918 % | 528 / 597 | -0.76 |
| 2019_sync | 56.446 % | 53.811 % | 55.119 % | 642 / 670 | -0.59 |
| 2019_shift12 | 56.363 % | 53.480 % | 54.912 % | 559 / 630 | -0.73 |
| 2017_19_separate | 56.431 % | 53.548 % | 54.977 % | 370 / 428 | -0.62 |
| 2017_19_sync | 56.437 % | 53.303 % | 54.857 % | 438 / 528 | -0.70 |
| 2017_19_shift12 | 56.375 % | 53.379 % | 54.864 % | 414 / 492 | -0.75 |

La garde d'une heure est appliquée aux deux sources ; pas de preuve de simultanéité au tick. INTERPRÉTATION : nouvelle source et antériorité vérifiées, mais 2020/21 sont des périodes exploratoires déjà regardées dans TRAME. Aucun ajustement hors TRAIN, aucun accès à la réserve. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Métriques et empreintes](metrics.json) · [source Kraken](../20261214_world_kraken_ethusd_hourly_prefix/REPORT.md).
