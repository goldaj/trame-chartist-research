# BTC H+1 : le retournement en fin de fenêtre ne bat pas le témoin inversé

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json)

Sur **2 915 heures** disjointes du premier test, le token de bascule finale spot/perpétuel fait **55,09 %** contre **55,49 %** pour CUT. Il corrige 44 décisions mais en dégrade 56. La version inversée fait **55,50 %** : score presque identique à CUT (52 corrections, 52 erreurs ajoutées), et supérieur à la vraie bascule. On ne retient donc pas cette représentation.

| Variante | 2020 | 2021 | Ensemble | Corrections / erreurs ajoutées |
|---|---:|---:|---:|---:|
| CUT local | 58,43 % | 52,64 % | 55,49 % | 0 / 0 |
| Activité seule | 58,20 % | 52,45 % | 55,29 % | 27 / 33 |
| Niveaux signés actuels | 58,55 % | 52,30 % | 55,37 % | 46 / 50 |
| Médiane et persistance | 58,34 % | 52,12 % | 55,19 % | 44 / 53 |
| Bascule finale | 58,28 % | 52,00 % | 55,09 % | 44 / 56 |
| Bascule inversée | 58,75 % | 52,31 % | 55,50 % | 52 / 52 |

Cette fois, les **14 archives** passent leurs empreintes ; **2 165 heures TRAIN** sur trois mois et 2 915 MONITOR sur quatre mois, toutes années prévues représentées. Les comparaisons exigent trois bougies horaires entièrement closes sur chaque marché, avant l'origine avec la marge prévue ; pas de remplissage hors marché. Mai/juin 2020 et 2021 sont distincts du lot précédent avril/juillet. Ces archives [de Binance](https://github.com/binance/binance-public-data#data-information) indiquent la clôture échange, pas une réception historique mesurée. Aucun cas individuel, aucune donnée de la réserve 2022–2026 et aucun ordre.

Le sens du découpage ne résout pas la faiblesse du signal sur cette cohorte, malgré une fenêtre d’entraînement plus large. Ne pas optimiser le seuil ou la coupure sur ces résultats. Rejeu : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 run.py <cache CUT> <dossier archives>`.
