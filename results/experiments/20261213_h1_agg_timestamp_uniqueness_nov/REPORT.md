# H1 : le biais de volume grossit, sans inversion de signe sur novembre

[Protocole avant essai](PROTOCOL.md) · [Code](check.py). Rejeu : `python check.py BTCUSDT-aggTrades-2021-11-01.zip` (archive épinglée et préqualifiée par identifiants). Le code applique exactement le même masque que sur janvier 2019, vérifié par la même fixture d'inversion.

| Jour | Fausses unicités | Volume admis naïf → corrigé | Flux net différent | Signe différent |
|---|---:|---:|---:|---:|
| [1er janv. 2019](../20261213_h1_agg_timestamp_uniqueness/REPORT.md) | 3 667 / 101 092 (3,63 %) | 5,84 % → 5,33 % | 24/24 h | 2/24 h |
| 1er nov. 2021 | 75 022 / 823 733 (9,11 %) | 10,63 % → 7,02 % | 24/24 h | 0/24 h |

En novembre, **les 1 440 minutes** sont concernées : le comptage naïf majore le volume du capteur d'environ **51,27 %** par rapport au capteur corrigé, mais les signes horaires résistent sur cette date. La multiplicité reste nécessaire pour un token qui encode amplitude ou rang ; le sens peut être moins sensible, sans garantie. Ce contrôle ne remplace ni une mesure des temps réseau ni un backtest sur une fenêtre continue. Pas de résultats par cas, aucun score prédictif, réserve fermée.