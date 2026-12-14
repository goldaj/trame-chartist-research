# J+1 : paire native et croisée avec entraînement Bitstamp pré-2020

714 jours WARM 2018–19, 730/730 jours MONITOR couverts, repli TWIN ailleurs. Même marché et mêmes dates par bras ; 14 bougies journalières complètes avec une journée de garde. Les données inverses sont des rapports spot, aucun proxy Binance ni fusion de bougies 1h et 1j.

| Bras | 2020 | 2021 | 2020–21 | Corrigées / ajoutées | Brier | Borne à 5 % du gain (points) |
|---|---:|---:|---:|---:|---:|---:|
| TWIN | 56.696 % | 55.838 % | 56.403 % | 0 / 0 | 0.24645 | 0.00 |
| implied | 56.255 % | 55.983 % | 56.401 % | 39 / 42 | 0.24650 | -2.27 |
| native | 54.515 % | 54.639 % | 54.868 % | 28 / 43 | 0.24669 | -3.32 |
| basis | 52.714 % | 54.213 % | 53.615 % | 56 / 77 | 0.24747 | -5.30 |
| lag7 | 53.538 % | 51.429 % | 52.687 % | 78 / 104 | 0.24952 | -6.44 |

Ce test chronologique ajoute de l'antériorité au corpus d'ajustement, mais 2020–21 ne sont pas un échantillon de confirmation neuf pour le projet. Aucun réglage hors WARM ni réserve ouverte. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Métriques et empreintes](metrics.json) · [pont source](../20261214_world_samevenue_eth_d1_early_bridge/REPORT.md).
