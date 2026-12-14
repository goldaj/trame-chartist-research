# WORLD — Le triangle horaire Kraken pré-2022 est vérifié

Le membre natif ETH/XBT répond finalement en HTTP 206 sur **1 400 000 octets**, sous le cap de 1 650 000. En-tête et méthode ZIP vérifiés ; l’extraction atteint le premier timestamp hors périmètre et s’arrête sans lire les prix de cette ligne. Dernière heure conservée : 31 décembre 2021 à 23 h UTC. SHA-256 du seul préfixe : `696e87a015c9a25db66b923bb04cde1627bd19896b536178088bfdc76f7c450e`. Pas de CRC global, pas d’archive brute conservée.

Sur les trois membres appariés sans imputation, le signe du rendement ETH/XBT direct s’oppose parfois à celui du différentiel des rendements ETH/USD et XBT/USD. Les deux rendements doivent chacun dépasser la tolérance en valeur absolue.

| Année | Heures communes | Oppositions (0 pb) | Oppositions (1 pb) |
|---|---:|---:|---:|
| 2017 | 8 707 | 1 532 | 1 452 |
| 2018 | 8 705 | 1 105 | 1 028 |
| 2019 | 8 755 | 1 064 | 975 |
| 2020 | 8 782 | 857 | 763 |
| 2021 | 8 754 | 523 | 457 |

Ces désaccords ne prouvent ni signal directionnel ni arbitrage ; les clôtures peuvent correspondre à des derniers échanges différents dans une même heure de marché. Les deux lectures sont à traiter comme des candidats différents, pas comme deux sources indépendantes ni à fusionner avec Binance. [Source officielle Kraken](https://support.kraken.com/articles/360047124832-downloadable-historical-ohlcvt-open-high-low-close-volume-trades-data?mode=consumerapp). [Protocole](PROTOCOL.md) et [rejeu](replay.py). Réserve fermée.
