# Dislocation de rang inter-actifs — résultat exploratoire J+1

Protocole [gelé avant calcul](PROTOCOL.md), commit 537bbf552e6a18dbc939dbdcba637d999df1ad5a. Deux replays identiques (SHA-256 agrégat 5fd0ac2173feeb7812f0e769ca23426d0d74f2024041bea9fcb179c0f79d07d9), 16 archives vérifiées, 184 contrôles de préfixe. 146 origines TRAIN par actif : les 34 observations initiales sont exclues pour que le retard 14 jours reste causal. Cela réduit le TRAIN de l'étude précédente ; aucune comparaison inter-lot de causalité n'est revendiquée. 365 jours 2019 et 731 jours 2020–21 par actif. 72 évaluations uniques, pas 144 car replay. Résultats en BA %, bornes en points, réparations/pertes vs LAST.

| Actif | Début | Bras | BA | Borne vs LAST | vs COUNT | vs PEER | R/P | Couverture |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | LAST | 51.005 | 0.000 | 0.206 | -3.619 | 0/0 | — |
| BTC | 2019 | COUNT8 | 45.337 | -11.122 | 0.000 | -11.788 | 47/68 | — |
| BTC | 2019 | PEERCOUNT | 51.651 | -2.309 | 0.797 | 0.000 | 23/22 | — |
| BTC | 2019 | OWNLOW | 51.519 | -1.947 | 0.639 | -1.584 | 15/14 | 117/365 |
| BTC | 2019 | PEERHIGH | 51.620 | -0.515 | 1.070 | -2.744 | 5/3 | 116/365 |
| BTC | 2019 | DISLOCATION | 51.304 | 0.000 | 0.655 | -3.358 | 2/1 | 6/365 |
| BTC | 2019 | DISLOCATION-LAG7 | 51.022 | -0.532 | 0.225 | -3.532 | 1/1 | 6/365 |
| BTC | 2019 | DISLOCATION-LAG14 | 51.005 | 0.000 | 0.206 | -3.619 | 0/0 | 6/365 |
| BTC | 2019 | CALENDAR | 51.038 | -0.841 | 0.635 | -3.178 | 2/2 | 40/365 |
| BTC | 2020 | LAST | 57.362 | 0.000 | 0.237 | -2.303 | 0/0 | — |
| BTC | 2020 | COUNT8 | 52.943 | -8.728 | 0.000 | -8.932 | 120/154 | — |
| BTC | 2020 | PEERCOUNT | 57.365 | -1.952 | 0.215 | 0.000 | 36/43 | — |
| BTC | 2020 | OWNLOW | 57.301 | -1.604 | -0.108 | -1.501 | 18/22 | 234/731 |
| BTC | 2020 | PEERHIGH | 57.509 | -0.451 | 0.360 | -1.978 | 6/6 | 230/731 |
| BTC | 2020 | DISLOCATION | 57.537 | -0.125 | 0.407 | -1.975 | 2/1 | 19/731 |
| BTC | 2020 | DISLOCATION-LAG7 | 57.411 | -0.344 | 0.329 | -2.131 | 2/2 | 19/731 |
| BTC | 2020 | DISLOCATION-LAG14 | 57.411 | -0.327 | 0.106 | -2.311 | 2/2 | 19/731 |
| BTC | 2020 | CALENDAR | 57.184 | -0.739 | -0.064 | -2.392 | 3/5 | 82/731 |
| ETH | 2019 | LAST | 56.510 | 0.000 | -0.270 | 0.528 | 0/0 | — |
| ETH | 2019 | COUNT8 | 51.904 | -9.641 | 0.000 | -5.959 | 29/47 | — |
| ETH | 2019 | PEERCOUNT | 52.652 | -7.129 | -4.736 | 0.000 | 29/41 | — |
| ETH | 2019 | OWNLOW | 55.100 | -3.585 | -1.583 | 0.526 | 18/22 | 114/365 |
| ETH | 2019 | PEERHIGH | 55.942 | -1.136 | -1.102 | -0.060 | 1/3 | 112/365 |
| ETH | 2019 | DISLOCATION | 56.226 | -0.852 | -0.505 | 0.015 | 0/1 | 2/365 |
| ETH | 2019 | DISLOCATION-LAG7 | 56.226 | -0.852 | -0.505 | 0.015 | 0/1 | 2/365 |
| ETH | 2019 | DISLOCATION-LAG14 | 56.775 | 0.000 | -0.032 | 0.917 | 1/0 | 2/365 |
| ETH | 2019 | CALENDAR | 56.451 | -1.044 | -0.185 | 0.528 | 3/3 | 40/365 |
| ETH | 2020 | LAST | 55.271 | 0.000 | 0.643 | -4.131 | 0/0 | — |
| ETH | 2020 | COUNT8 | 51.169 | -7.821 | 0.000 | -10.176 | 100/121 | — |
| ETH | 2020 | PEERCOUNT | 57.356 | -0.102 | 2.121 | 0.000 | 67/60 | — |
| ETH | 2020 | OWNLOW | 56.762 | -0.568 | 1.499 | -1.809 | 42/36 | 237/731 |
| ETH | 2020 | PEERHIGH | 56.086 | 0.029 | 1.416 | -3.445 | 9/4 | 246/731 |
| ETH | 2020 | DISLOCATION | 55.547 | 0.000 | 0.880 | -3.831 | 2/0 | 21/731 |
| ETH | 2020 | DISLOCATION-LAG7 | 54.898 | -0.856 | 0.209 | -4.576 | 0/3 | 21/731 |
| ETH | 2020 | DISLOCATION-LAG14 | 55.547 | 0.000 | 0.890 | -3.919 | 2/0 | 21/731 |
| ETH | 2020 | CALENDAR | 55.561 | -0.411 | 0.974 | -3.539 | 7/6 | 82/731 |
| XRP | 2019 | LAST | 58.100 | 0.000 | 1.549 | -1.278 | 0/0 | — |
| XRP | 2019 | COUNT8 | 53.899 | -6.960 | 0.000 | -6.400 | 42/60 | — |
| XRP | 2019 | PEERCOUNT | 56.267 | -4.955 | -1.870 | 0.000 | 42/44 | — |
| XRP | 2019 | OWNLOW | 58.522 | -2.708 | 0.250 | 0.020 | 27/23 | 115/365 |
| XRP | 2019 | PEERHIGH | 59.638 | 0.385 | 3.177 | 0.342 | 7/1 | 122/365 |
| XRP | 2019 | DISLOCATION | 59.163 | 0.325 | 2.682 | -0.318 | 4/0 | 9/365 |
| XRP | 2019 | DISLOCATION-LAG7 | 58.650 | 0.000 | 2.091 | -0.663 | 2/0 | 9/365 |
| XRP | 2019 | DISLOCATION-LAG14 | 58.356 | 0.000 | 1.877 | -1.108 | 1/0 | 9/365 |
| XRP | 2019 | CALENDAR | 57.360 | -2.285 | 0.705 | -2.415 | 4/6 | 40/365 |
| XRP | 2020 | LAST | 56.684 | 0.000 | 2.415 | -1.261 | 0/0 | — |
| XRP | 2020 | COUNT8 | 51.982 | -7.148 | 0.000 | -6.477 | 59/89 | — |
| XRP | 2020 | PEERCOUNT | 55.998 | -2.941 | 1.428 | 0.000 | 71/82 | — |
| XRP | 2020 | OWNLOW | 55.629 | -3.075 | 0.820 | -1.937 | 35/46 | 244/731 |
| XRP | 2020 | PEERHIGH | 56.357 | -1.150 | 2.052 | -1.535 | 8/11 | 248/731 |
| XRP | 2020 | DISLOCATION | 56.715 | -0.546 | 2.449 | -1.230 | 3/3 | 26/731 |
| XRP | 2020 | DISLOCATION-LAG7 | 56.699 | -0.806 | 2.220 | -1.374 | 3/3 | 26/731 |
| XRP | 2020 | DISLOCATION-LAG14 | 56.570 | -0.752 | 2.340 | -1.496 | 3/4 | 26/731 |
| XRP | 2020 | CALENDAR | 57.035 | -0.607 | 2.659 | -0.824 | 9/7 | 82/731 |
| LTC | 2019 | LAST | 53.709 | 0.000 | -2.146 | -3.429 | 0/0 | — |
| LTC | 2019 | COUNT8 | 54.032 | -1.874 | 0.000 | -3.163 | 33/31 | — |
| LTC | 2019 | PEERCOUNT | 54.557 | -1.953 | -2.255 | 0.000 | 35/31 | — |
| LTC | 2019 | OWNLOW | 54.377 | -2.006 | -2.098 | -1.497 | 22/19 | 130/365 |
| LTC | 2019 | PEERHIGH | 54.227 | -0.469 | -1.829 | -3.023 | 5/3 | 120/365 |
| LTC | 2019 | DISLOCATION | 54.249 | 0.000 | -1.662 | -2.992 | 2/0 | 8/365 |
| LTC | 2019 | DISLOCATION-LAG7 | 53.431 | -0.833 | -2.599 | -3.791 | 0/1 | 9/365 |
| LTC | 2019 | DISLOCATION-LAG14 | 53.431 | -0.824 | -2.364 | -3.626 | 0/1 | 9/365 |
| LTC | 2019 | CALENDAR | 53.416 | -1.117 | -2.572 | -3.784 | 2/3 | 40/365 |
| LTC | 2020 | LAST | 53.245 | 0.000 | -3.696 | -0.458 | 0/0 | — |
| LTC | 2020 | COUNT8 | 55.104 | -0.024 | 0.000 | 1.256 | 68/59 | — |
| LTC | 2020 | PEERCOUNT | 51.372 | -4.162 | -5.976 | 0.000 | 55/76 | — |
| LTC | 2020 | OWNLOW | 53.670 | -1.558 | -3.363 | 0.901 | 36/37 | 232/731 |
| LTC | 2020 | PEERHIGH | 52.644 | -1.221 | -4.483 | -1.031 | 3/8 | 238/731 |
| LTC | 2020 | DISLOCATION | 53.261 | -0.264 | -3.703 | -0.443 | 1/1 | 16/731 |
| LTC | 2020 | DISLOCATION-LAG7 | 53.162 | -0.714 | -3.958 | -0.427 | 3/4 | 16/731 |
| LTC | 2020 | DISLOCATION-LAG14 | 53.131 | -0.632 | -3.936 | -0.705 | 1/2 | 15/731 |
| LTC | 2020 | CALENDAR | 53.498 | -0.625 | -3.608 | -0.045 | 8/7 | 82/731 |

## Interprétation et décision

- BTC : conjonction très rare (6/365 et 19/731). Deux corrections contre une perte dans chaque cohorte ; 51,304 puis 57,537 %, contre 51,005 puis 57,362 pour LAST. Borne nulle puis négative (−0,125 pp), et sous le témoin PEERCOUNT en borne. Le signal n'est pas établi. Retards 7/14 jours proches du témoin.
- XRP 2019 : PEERHIGH 59,638 %, sept réparations/une perte, bornes +0,385/+3,177/+0,342 pp contre les trois témoins ; mais 2020–21 56,357 % sous LAST 56,684, huit réparations/onze pertes, borne −1,150. Aucun transport. Cela ne constitue ni une validation indépendante ni une nouvelle référence.
- ETH 2020–21 : PEERHIGH améliore LAST en borne (+0,029) mais reste sous PEERCOUNT (borne −3,445). LTC n'a pas de gain robuste contre les trois témoins.
- La dislocation seule est trop rare pour vérifier son intérêt ; des rendements normalisés simultanés peuvent rester corrélés. On ne déduit pas de rentabilité, pas d'ajustement rétrospectif des seuils ni de promotion. Réserve 2022–26 fermée. Résultats des témoins locaux, non appariés aux références gelées CUT/TWIN.
