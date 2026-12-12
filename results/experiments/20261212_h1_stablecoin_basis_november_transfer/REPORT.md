# H+1 : le pilote stablecoins ne corrige aucune erreur nette en novembre

[Protocole](PROTOCOL.md) · [Code](check.py). Rejeu figé du [modèle initial](../20261212_h1_stablecoin_two_regime_pilot/REPORT.md), sans modifier l'apprentissage de mars 2020 (740 h). Six ZIP aux SHA épinglés ; novembre 2021 est repris du cache [contrôlé à J+1](../20261212_d1_stablecoin_duration_november_transfer/REPORT.md). **719 heures** appariées après la première heure perdue pour le témoin retardé. Cibles et origines pré-2022, même seuil et UTC pour tous.

| Bras | Précision équilibrée | Brier | Corrections / nouvelles erreurs vs CUT |
|---|---:|---:|---:|
| CUT | 55,297 % | 0,25046 | 0 / 0 |
| Recalage constant | 53,500 % | 0,24998 | 7 / 19 |
| Médiane des trois écarts à 1 USDT | 52,770 % | 0,24981 | 8 / 25 |
| Dispersion seule | 55,250 % | 0,25059 | 16 / 17 |
| Les deux | 55,326 % | 0,25037 | 10 / 10 |
| Même contenu retardé | 55,037 % | 0,25023 | 13 / 14 |

Le modèle combiné change vingt directions, **aucune correction nette** et **+0,029 point** du fait des poids de classe. L'amélioration de Brier face à CUT est minime et inférieure au témoin retardé. Cela ne reproduit pas de gain substantiel, aucune promotion. On ne teste ici ni une parité USD indépendante ni les flux d'offre on-chain.

`PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python check.py <cache-privé>`. Statistiques de recherche non commerciale dérivées de [Binance Vision](https://github.com/binance/binance-public-data/blob/master/README.md), CC BY-NC-SA 4.0, [conditions](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md). Pas de cours, prédictions individuelles ou accès à la réserve.
