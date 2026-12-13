# Archives Binance : une partie de la couverture vient du calendrier et des prévisions TWIN

Sur les 46 dates du [rapport J+1](../20261213_d1_binance_trade_archive_opportunity/REPORT.md), la première origine atteint **27 erreurs de TWIN** (1 baisse, 26 hausses). La précision équilibrée maximale si toutes étaient réparées est **55,902 %** sur les 1 826 dates natives.

| Témoin sur 365 origines 2019 | Erreurs accessibles attendues | Plafond attendu |
|---|---:|---:|
| Même trimestre et jour de semaine | 23,385 | 55,724 % |
| Même calendrier **et** même direction prévue par TWIN | 24,493 | 55,775 % |

Sur 9 999 tirages, la part descriptive atteignant le plafond du stock est 2,17 % puis 5,09 % (+1 au numérateur et dénominateur). Ces tirages ne préservent pas la dépendance temporelle, et ils ne valident pas une nouvelle règle. Le contraste le plus strict réduit l'écart de plafond à **+0,128 point**. Il persiste un peu de concentration, mais le test ne lit même pas le contenu des transactions : ce n'est pas un attribut de leur côté preneur ou de leur ordre. Le lot demeure loin de 60 % même avec correction parfaite.

Deux rejeux identiques. [Protocole](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json). `python run.py <TWIN.npz> <dossier archives publiques Binance>`. Aucun prix lu, aucun fit ni réserve.
