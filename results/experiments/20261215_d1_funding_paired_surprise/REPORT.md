# D1 · Le rang relatif des financements BTC et ETH n’améliore pas TWIN

**2 193 échéances** BTC et ETH sont appariées, à partir des [archives publiques Binance](https://data.binance.vision/?prefix=data/futures/um/monthly/fundingRate/). Lire chaque paire après le calcul le plus tardif et une heure d’attente, arrondie au bord horaire supérieur, jamais une échéance différente entre les deux flux. Fit sur **333** jours 2020, test sur **364** jours 2021 tous éligibles, dont 174 avec au moins une discordance de rang dans les trois derniers paiements. Cible BTC/USD Bitstamp, pas le rendement du contrat ni de stratégie de financement.

| Bras | Précision équilibrée | Réparées / dégradées |
|---|---:|---:|
| TWIN local | 55,838 % | 0 / 0 |
| Niveaux BTC/ETH seuls, séparés ou ensemble | 55,838 % | 0 / 0 |
| Rangs et discordance | 53,628 % | 21 / 29 |
| Rangs retardés de douze paiements | 53,310 % | 24 / 33 |

Le modèle de rang conjoint perd **2,211 points** (IC95 mensuel [−6,376 ; +1,966]), quoique son Brier se réduise légèrement (0,249332 contre 0,249992). Ce résultat n’est pas une preuve d’absence d’information dans tout le financement, mais ce montage ne relève pas la direction. Le score TWIN local ne remplace pas la référence globale 54,521 %. Mutation des événements indisponibles vérifiée. Réserve fermée.

Rejouer au sein du corpus `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python check.py`, chemins attendus `funding_sources` et `ethfunding_sources` ; SHA officiels et métriques agrégées seules publiées.
