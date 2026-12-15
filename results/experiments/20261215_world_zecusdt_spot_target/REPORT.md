# WORLD · ZEC/USDT au comptant : le gain de 2021 s’inverse si le train est allongé

Archives de clôtures UTC de la [paire spot Binance](https://developers.binance.com/en/docs/catalog/core-trading-spot-trading/api/rest-api/market), trois extractions historiques, **1 016 clôtures** utilisables après exclusion du premier bord UTC 2022. On ne confond pas cette cible avec les futures/perpétuels ZEC ou avec ZEC/USD. L’entraînement gèle 274 cas 2019, ou 640 cas jusqu’à fin 2020 pour le même lot de test 2021.

| Train / lot | Rendements seuls | Boucle stricte | Boucle libre |
|---|---:|---:|---:|
| 2019 / 2020 (366 j) | 54,674 % | 53,831 % | 54,393 % |
| 2019 / 2021 (365 j) | 50,606 % | 52,021 % | 50,418 % |
| 2019–20 / 2021 (365 j) | 49,766 % | 48,351 % | 49,282 % |

Le train court donne **5 corrections et aucun dégât** sur 2021 (+1,415 point, IC95 hebdomadaire descriptif [+0,298 ; +2,708]). Le train étendu sur le même lot donne **3 corrections pour 8 dégâts** (−1,415 point, IC [−3,330 ; +0,340]). La variante n’est pas robuste d’une fenêtre d’entraînement à l’autre ni en 2020. La durée et l’époque d’entraînement diffèrent ; ne pas conclure qu'un train court est généralement meilleur, ni importer ce résultat vers BTC. Aucun ajustement des hypothèses après lecture.

Rejouer `OPENBLAS_NUM_THREADS=1 python check.py répertoire-des-réponses-JSON`, SHA de chaque réponse dans metrics.json. Les trois appels sont formés via l'hôte public `data-api.binance.vision` et la route `/api/v3/klines` : symbole `ZECUSDT`, intervalle `1d`, `startTime` au premier minuit UTC de l'année et `endTime` une milliseconde avant l'année suivante. Aucune valeur brute ni résultat individuel publié, réserve 2022–26 fermée.
