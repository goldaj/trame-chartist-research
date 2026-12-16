# BTC J+1 : le petit gain du témoin simple ne remonte pas dans le temps

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json)

Le correcteur rendement/volatilité fait **53,60 %** contre **54,01 %** pour TWIN, sur **1 461 jours**. Il aide en 2020 et 2021, mais perd en 2018 et 2019. Le gain ne se transfère donc pas à toutes les périodes. Borne inférieure unilatérale à 95 % du gain équilibré : **−1,24 point**, sur 4 096 tirages de blocs de 14 jours, appariés par année.

| Sous-lot | TWIN | Simple | Même correction retardée d’un jour |
|---|---:|---:|---:|
| 2018 | 49,92 % | 47,76 % | 48,06 % |
| 2019 | 52,50 % | 51,72 % | 50,27 % |
| 2020 | 56,65 % | 57,71 % | 56,18 % |
| 2021 | 55,70 % | 56,25 % | 52,41 % |
| Ensemble | 54,01 % | 53,60 % | 51,96 % |

TWIN et les deux bras couvrent les mêmes origines. Le correcteur simple change 56 décisions, en répare 25 et en dégrade 31. Chaque année refit séparément à la date de clôture d'entraînement du TWIN épinglé, strictement antérieure à la première cible ; ces résultats peuvent donc différer du fit unique du test initial. Les heures de disponibilité appliquent la même marge prudente. Les premiers lots restent une robustesse rétrospective, pas un holdout indépendant, et la réserve 2022–2026 demeure fermée.

**Décision :** garder le simple comme témoin, pas comme nouveau repère ni signal confirmé. Ne pas choisir un seuil ou une période d'entraînement pour récupérer artificiellement le score de 2020–2021.

Rejeu : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 run.py <racine-des-caches-pre2022>`.
