# H1 · L’ordre relatif ETH/BTC ne relève pas CUT

8 629 cas TRAIN 2020, deux lots test 2021 de 4 344 et 4 415 heures, dont 4 287 et 4 371 jointures valides ; CUT conservé ailleurs. Deux paires spot Binance BTCUSDT et ETHBTC, sept heures à clôture irrégulière rejetées pour chacune. Dernière clôture autorisée au moins une heure avant la prévision BTC/USD Bitstamp. Contrôles de lacune et mutation future réussis.

| Bras | 2021 S1 | 2021 S2 |
|---|---:|---:|
| CUT local | 52,643 % | 54,962 % |
| BTC/USDT seul | 52,643 % | 54,962 % |
| Marges des deux paires | 52,643 % | 54,962 % |
| Ordre relatif réel | 52,526 % | 54,871 % |
| Témoin de rotation | 52,573 % | 54,916 % |

Le vrai ordre répare 2/3 décisions et en dégrade 7/7. IC95 de son écart à CUT : [−0,282 ; +0,043], puis [−0,249 ; +0,061] points. Brier quasi inchangé et légèrement moins bon que CUT dans les deux lots. La rotation préserve les descripteurs des paires et ne fait pas moins bien. Pas de signal répliqué ni ajustement après test.

Rejouer au sein du corpus : `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python check.py répertoire_BTCUSDT répertoire_ETHBTC`. Empreintes et agrégats seuls sont publiés. Cette analyse ne confond pas USDT et USD, aucun ordre, réserve fermée.
