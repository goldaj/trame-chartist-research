# Offre de stablecoins : deuxième source, distincte des cours

[Protocole](PROTOCOL.md) · [Code](check.py). Requêtes bornées à la [Community API de Coin Metrics](https://github.com/coinmetrics/product-docs/blob/master/docs/packages/coin-metrics-community-data.md), métrique `SplyCur` journalière, sans compte. Dans chaque fenêtre, huit dates par actif, toutes avec des valeurs indexées à **00 h UTC**. L'index de série ne constitue pas un horaire de mise à disposition ; aucun backtest ne doit traiter le point comme déjà connu à l'ouverture de sa journée.

| Fenêtre de dates indexées | Variation nette relative du stock USDC | USDT | SHA-256 de la réponse |
|---|---:|---:|---|
| 9–16 mars 2020 | +31,39 % | +6,76 % | `9d5ec0ea72dc630f06b8b5f5cffee98c76f85745cf8249264c63f48ae0faba29` |
| 13–20 décembre 2021 | +1,61 % | +1,25 % | `08bf3e96ace91296af4f2dedfdb20378e16d16be5ceeaf38f174caac5de75f85` |

Une différence entre deux stocks agrégés ne révèle ni le nombre d'émissions/rachats bruts ni leur moment, ni la pression effectivement arrivée sur une plateforme. Ne pas traiter les agrégats par ticker comme l'ERC-20 Ethereum seul ni déduire une causalité de deux semaines. La voie de qualification suivante est de corroborer des événements de mint/burn par bloc et réseau puis fixer une horloge conservatrice, ou de prouver la disponibilité historique du point journalier. `python check.py <cache-privé>`. Aucun niveau brut, aucune cible BTC, aucun score ni lecture de réserve.
