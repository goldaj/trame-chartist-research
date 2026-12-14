# J+1 : réplication Kraken de la règle de double parité

WARM : **1061 jours** en 2017–19, 364 jours avec 2020 seul. « BIT » garde BTC/USD Bitstamp, « KRA » utilise XBT/USD Kraken, ETH/USD Kraken dans les deux. Normal/croisé répartit les heures ; la règle ne vote que si les deux experts contredisent TWIN. Aucun délai fixe après un changement, même masque d’origines et repli pour les deux venues.

| Train / BTC / test | Support | TWIN % | Parités isolées % | Consensus % | Corrigées / ajoutées | Borne absolue 5 % |
|---|---:|---:|---:|---:|---:|---:|
| long/BIT/2020 | 365/366 | 56.696 | 49.853 / 48.527 | 51.210 | 38/59 | 47.334 |
| long/BIT/2021 | 361/364 | 55.838 | 47.593 / 48.435 | 47.849 | 48/77 | 44.929 |
| long/KRA/2020 | 365/366 | 56.696 | 50.496 / 47.338 | 51.853 | 24/37 | 47.319 |
| long/KRA/2021 | 361/364 | 55.838 | 48.707 / 48.719 | 50.381 | 32/51 | 45.955 |
| near/BIT/2021 | 361/364 | 55.838 | 58.415 / 55.654 | 58.623 | 31/21 | 54.338 |
| near/KRA/2021 | 361/364 | 55.838 | 58.098 / 55.570 | 56.071 | 17/16 | 52.551 |

Le plateau exploratoire de [59,907 % en 2021 dans la configuration précédente](../20261214_valid_j1_parity_consensus_uncertainty/REPORT.md) ne se reporte pas automatiquement lors d’un changement de venue, de quote ou de fenêtre d’apprentissage. Toutes les valeurs testées sont 2020–21, indépendantes de leur WARM chrono mais pas neuves pour le programme ; réserve fermée. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Métriques et empreintes](metrics.json).
