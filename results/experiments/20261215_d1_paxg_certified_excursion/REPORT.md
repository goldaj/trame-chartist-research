# D1 · Le token d'incertitude PAXG ne révèle pas de signal BTC

| Bras | Avant le nouveau tick (238 j) | Après (125 j) | Année (364 j) |
|---|---:|---:|---:|
| TWIN | 55,151 % | 56,810 % | 55,838 % |
| Retours BTC seuls | 48,664 % | 51,984 % | 49,940 % |
| PAXG central | 47,046 % | 52,765 % | 49,133 % |
| PAXG côté certifié sous ±1/3 USDT | 47,866 % | 52,010 % | 49,438 % |
| PAXG certifié retardé de 24 h | 48,212 % | 47,184 % | 47,997 % |

Le token d’incertitude change 432 des 1 400 blocs et au moins un bloc sur 264 des 350 fenêtres disponibles. Malgré cette différence, il ne bat pas le BTC seul sur l'année et perd son modeste avantage sur PAXG central après le changement de tick. C'est la sensibilité d'un encodage, pas une reconstruction du niveau latent ni une conclusion sur l'or physique. TRAIN court (112 origines), aucune modification de l'étiquette BTC et repli normal au manque de données.

[Protocole](PROTOCOL.md) fixé à `efef7118a8679c3cbf1a2253a0bea38cbdaef631`, [mesures](metrics.json), [code et empreintes](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BINANCE_BTC_1H TWIN_NPZ ../20261215_h1_trade_size_regime/check.py DOSSIER_PAXG_H1`. Équivalence centrale/intervalle nul, précontrôle UTC et mutation tardive passés. Aucune réserve ouverte.