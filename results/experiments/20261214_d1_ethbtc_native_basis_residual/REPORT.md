# J+1 : la base ETH/BTC face à l’écart de signe seul

346 jours WARM et 350/364 jours MONITOR couverts, repli TWIN ailleurs. Même support de 48 heures pour que le témoin retardé porte sur les mêmes jours ; une heure de garde. Les écarts ETH/BTC mesurent les différences entre cote native de la paire et croisement ETHUSDT/BTCUSDT, pas l’existence d’un gain d’arbitrage.

| Bras | Précision équilibrée | Corrections / erreurs ajoutées | Brier | Borne à 5 % du gain (points) | Champs non constants en train |
|---|---:|---:|---:|---:|---:|
| TWIN | 55.838 % | 0 / 0 | 0.24999 | 0.00 | 0/0 |
| implied | 53.262 % | 55 / 64 | 0.24671 | -6.97 | 3/3 |
| native | 54.899 % | 60 / 63 | 0.24660 | -5.50 | 6/6 |
| basis | 54.558 % | 56 / 60 | 0.24696 | -5.92 | 6/6 |
| oppositions | 54.911 % | 59 / 62 | 0.24651 | -5.11 | 5/6 |
| basis_lag24 | 49.683 % | 49 / 71 | 0.24890 | -11.47 | 6/6 |

Ajustement et retrait de colonnes constantes en WARM uniquement. Pas de sélection sur MONITOR ni d'accès à la réserve. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Métriques et empreintes](metrics.json) · [audit des variations source](../20261214_world_native_implied_ethbtc_roundtrip/REPORT.md).
