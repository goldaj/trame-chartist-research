# Support directionnel par géométrie des rangs non quantifiés

Préenregistré avant calcul. Deux replays JSON identiques ; 10 contrôles synthétiques et 116 contrôles de préfixe, 3620 origines avant la réserve. Le vote est inchangé ; les rangs de range/volume sont toujours discrets à granularité 1/32, la position de clôture reste numérique. 48 scores témoins et 30 nouveaux scores, 24 oracles dont 18 témoins ; ne pas assimiler aux expériences indépendantes.

## 2015–2015 (365 origines, TRAIN 698, CAL 365)

Seuils CAL (joint, max marginal, euclidien) : 0.75 / 0.5 / 0.5.

| Bras | BA % | bascules vs LAST | R/D | borne vs LAST pp | borne vs JOINT | borne vs RANK-LAG | borne vs RANK-MARG | borne vs RANK-EUCLID |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 44.059 | 0 | 0/0 | 0.000 | -7.929 | -9.955 | -4.807 | -3.960 |
| COUNT | 55.274 | 239 | 139/100 | 4.540 | 3.273 | 0.467 | 3.797 | 4.801 |
| VOTE | 47.863 | 163 | 88/75 | -0.551 | -1.472 | -3.294 | -1.316 | -0.140 |
| JOINT | 47.099 | 130 | 70/60 | -1.549 | 0.000 | -5.217 | -2.230 | -0.783 |
| MARGINAL | 48.014 | 94 | 54/40 | -0.270 | -1.198 | -4.381 | -1.248 | 0.258 |
| EUCLID | 46.917 | 72 | 41/31 | -1.226 | -2.752 | -5.705 | -2.195 | -0.543 |
| JOINT-LAG | 48.162 | 144 | 79/65 | 0.113 | -1.766 | -2.940 | -0.947 | 0.276 |
| JOINT-INVERSE | 44.824 | 33 | 18/15 | -1.472 | -8.225 | -9.487 | -5.153 | -4.397 |
| RANK-JOINT | 48.379 | 129 | 72/57 | -0.191 | -0.651 | -3.830 | -0.856 | 0.240 |
| RANK-MARG | 46.168 | 65 | 36/29 | -0.686 | -3.919 | -6.309 | 0.000 | -0.018 |
| RANK-EUCLID | 44.723 | 68 | 35/33 | -2.461 | -5.384 | -8.170 | -2.848 | 0.000 |
| RANK-LAG | 49.210 | 140 | 79/61 | 0.835 | -0.746 | 0.000 | 0.245 | 1.137 |
| RANK-INVERSE | 43.543 | 34 | 16/18 | -2.547 | -8.926 | -10.316 | -5.747 | -4.886 |

Oracle joint ternarisé 63.387 %, joint rangs 63.885 % ; non prédictif.

## 2016–2016 (366 origines, TRAIN 1063, CAL 365)

Seuils CAL (joint, max marginal, euclidien) : 1 / 1 / 1.

| Bras | BA % | bascules vs LAST | R/D | borne vs LAST pp | borne vs JOINT | borne vs RANK-LAG | borne vs RANK-MARG | borne vs RANK-EUCLID |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 46.932 | 0 | 0/0 | 0.000 | -8.256 | -8.256 | -8.256 | -8.256 |
| COUNT | 54.954 | 212 | 118/94 | 2.702 | -0.856 | -0.856 | -0.856 | -0.856 |
| VOTE | 50.375 | 157 | 84/73 | -1.551 | 0.000 | 0.000 | 0.000 | 0.000 |
| JOINT | 50.375 | 157 | 84/73 | -1.551 | 0.000 | 0.000 | 0.000 | 0.000 |
| MARGINAL | 51.630 | 134 | 76/58 | -0.524 | -0.615 | -0.615 | -0.615 | -0.615 |
| EUCLID | 50.375 | 157 | 84/73 | -1.551 | 0.000 | 0.000 | 0.000 | 0.000 |
| JOINT-LAG | 50.375 | 157 | 84/73 | -1.551 | 0.000 | 0.000 | 0.000 | 0.000 |
| JOINT-INVERSE | 46.932 | 0 | 0/0 | 0.000 | -8.256 | -8.256 | -8.256 | -8.256 |
| RANK-JOINT | 50.375 | 157 | 84/73 | -1.551 | 0.000 | 0.000 | 0.000 | 0.000 |
| RANK-MARG | 50.375 | 157 | 84/73 | -1.551 | 0.000 | 0.000 | 0.000 | 0.000 |
| RANK-EUCLID | 50.375 | 157 | 84/73 | -1.551 | 0.000 | 0.000 | 0.000 | 0.000 |
| RANK-LAG | 50.375 | 157 | 84/73 | -1.551 | 0.000 | 0.000 | 0.000 | 0.000 |
| RANK-INVERSE | 46.932 | 0 | 0/0 | 0.000 | -8.256 | -8.256 | -8.256 | -8.256 |

Oracle joint ternarisé 69.899 %, joint rangs 69.899 % ; non prédictif.

## 2017–2017 (365 origines, TRAIN 1428, CAL 366)

Seuils CAL (joint, max marginal, euclidien) : 0.75 / 0.75 / 0.5.

| Bras | BA % | bascules vs LAST | R/D | borne vs LAST pp | borne vs JOINT | borne vs RANK-LAG | borne vs RANK-MARG | borne vs RANK-EUCLID |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 53.403 | 0 | 0/0 | 0.000 | 1.780 | 0.340 | 0.564 | -0.608 |
| COUNT | 49.180 | 214 | 99/115 | -10.027 | -5.116 | -6.425 | -5.882 | -8.505 |
| VOTE | 47.705 | 173 | 76/97 | -8.620 | -2.680 | -4.768 | -5.062 | -7.053 |
| JOINT | 48.781 | 150 | 68/82 | -7.335 | 0.000 | -3.807 | -3.697 | -5.678 |
| MARGINAL | 49.640 | 158 | 72/86 | -6.577 | -1.408 | -3.075 | -3.336 | -4.516 |
| EUCLID | 50.209 | 146 | 67/79 | -6.077 | -0.713 | -2.204 | -2.741 | -4.020 |
| JOINT-LAG | 49.072 | 132 | 58/74 | -8.089 | -2.709 | -3.533 | -4.148 | -5.837 |
| JOINT-INVERSE | 52.328 | 23 | 8/15 | -2.680 | 0.048 | -0.910 | -1.216 | -2.206 |
| RANK-JOINT | 49.779 | 132 | 60/72 | -6.291 | -1.736 | -3.829 | -1.288 | -3.391 |
| RANK-MARG | 49.441 | 131 | 59/72 | -7.140 | -2.310 | -4.737 | 0.000 | -3.900 |
| RANK-EUCLID | 50.824 | 87 | 40/47 | -5.378 | -1.598 | -3.102 | -1.290 | 0.000 |
| RANK-LAG | 49.502 | 122 | 53/69 | -7.314 | -2.119 | 0.000 | -4.456 | -5.770 |
| RANK-INVERSE | 51.330 | 41 | 16/25 | -5.220 | -1.120 | -1.549 | -3.671 | -4.865 |

Oracle joint ternarisé 71.542 %, joint rangs 69.591 % ; non prédictif.

## 2018–2018 (365 origines, TRAIN 1794, CAL 365)

Seuils CAL (joint, max marginal, euclidien) : 0.75 / 0.5 / 0.75.

| Bras | BA % | bascules vs LAST | R/D | borne vs LAST pp | borne vs JOINT | borne vs RANK-LAG | borne vs RANK-MARG | borne vs RANK-EUCLID |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 55.632 | 0 | 0/0 | 0.000 | -3.109 | -5.436 | -0.561 | -2.303 |
| COUNT | 51.347 | 95 | 40/55 | -7.594 | -7.935 | -10.188 | -6.164 | -7.057 |
| VOTE | 53.861 | 148 | 71/77 | -5.790 | -2.196 | -4.221 | -1.678 | -1.663 |
| JOINT | 54.399 | 134 | 65/69 | -5.082 | 0.000 | -4.440 | -1.094 | -0.985 |
| MARGINAL | 54.399 | 134 | 65/69 | -5.082 | 0.000 | -4.440 | -1.094 | -0.985 |
| EUCLID | 54.399 | 134 | 65/69 | -5.082 | 0.000 | -4.440 | -1.094 | -0.985 |
| JOINT-LAG | 54.978 | 140 | 69/71 | -4.917 | -1.366 | -2.947 | -0.447 | -0.796 |
| JOINT-INVERSE | 55.094 | 14 | 6/8 | -2.196 | -3.931 | -5.585 | -1.319 | -2.857 |
| RANK-JOINT | 54.172 | 115 | 55/60 | -5.549 | -1.969 | -4.707 | -0.814 | -0.289 |
| RANK-MARG | 52.765 | 78 | 34/44 | -6.345 | -4.805 | -6.859 | 0.000 | -3.643 |
| RANK-EUCLID | 53.634 | 113 | 53/60 | -5.901 | -2.496 | -5.537 | -1.629 | 0.000 |
| RANK-LAG | 56.375 | 127 | 65/62 | -4.018 | -0.602 | 0.000 | 0.375 | -0.030 |
| RANK-INVERSE | 55.321 | 33 | 16/17 | -2.067 | -3.506 | -5.591 | -1.366 | -3.225 |

Oracle joint ternarisé 73.347 %, joint rangs 70.648 % ; non prédictif.

## 2019–2019 (365 origines, TRAIN 2159, CAL 365)

Seuils CAL (joint, max marginal, euclidien) : 0.75 / 0.75 / 0.75.

| Bras | BA % | bascules vs LAST | R/D | borne vs LAST pp | borne vs JOINT | borne vs RANK-LAG | borne vs RANK-MARG | borne vs RANK-EUCLID |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 48.995 | 0 | 0/0 | 0.000 | -8.148 | -6.599 | -7.988 | -8.297 |
| COUNT | 50.239 | 229 | 116/113 | -5.216 | -5.968 | -6.352 | -7.523 | -9.436 |
| VOTE | 51.785 | 183 | 96/87 | -2.419 | 0.000 | -2.443 | -3.311 | -5.404 |
| JOINT | 51.785 | 183 | 96/87 | -2.419 | 0.000 | -2.443 | -3.311 | -5.404 |
| MARGINAL | 54.197 | 143 | 81/62 | 0.437 | -0.611 | -0.159 | -0.258 | -1.937 |
| EUCLID | 53.898 | 132 | 75/57 | 0.537 | -1.158 | -0.563 | -0.391 | -1.950 |
| JOINT-LAG | 51.785 | 183 | 96/87 | -2.419 | 0.000 | -2.443 | -3.311 | -5.404 |
| JOINT-INVERSE | 48.995 | 0 | 0/0 | 0.000 | -8.148 | -6.599 | -7.988 | -8.297 |
| RANK-JOINT | 52.900 | 138 | 76/62 | -0.307 | -1.411 | -1.073 | -1.156 | -2.458 |
| RANK-MARG | 52.618 | 139 | 76/63 | -0.640 | -1.684 | -1.252 | 0.000 | -3.113 |
| RANK-EUCLID | 53.615 | 127 | 72/55 | 1.053 | -1.805 | -1.219 | -1.426 | 0.000 |
| RANK-LAG | 50.822 | 130 | 68/62 | -2.656 | -4.359 | 0.000 | -5.621 | -7.063 |
| RANK-INVERSE | 47.880 | 45 | 20/25 | -3.686 | -8.114 | -7.382 | -8.924 | -10.242 |

Oracle joint ternarisé 75.386 %, joint rangs 69.803 % ; non prédictif.

## 2020–2021 (731 origines, TRAIN 2524, CAL 365)

Seuils CAL (joint, max marginal, euclidien) : 1 / 0.75 / 1.

| Bras | BA % | bascules vs LAST | R/D | borne vs LAST pp | borne vs JOINT | borne vs RANK-LAG | borne vs RANK-MARG | borne vs RANK-EUCLID |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 57.362 | 0 | 0/0 | 0.000 | 0.661 | 1.459 | 0.625 | 1.507 |
| COUNT | 52.992 | 232 | 99/133 | -7.871 | -3.931 | -2.969 | -4.021 | -2.797 |
| VOTE | 52.064 | 307 | 133/174 | -8.895 | -1.585 | -0.373 | -2.933 | 0.000 |
| JOINT | 52.995 | 293 | 130/163 | -8.089 | 0.000 | 0.161 | -1.890 | 0.294 |
| MARGINAL | 53.277 | 271 | 121/150 | -7.618 | -0.721 | -0.195 | -1.891 | -0.116 |
| EUCLID | 54.353 | 210 | 94/116 | -6.017 | -0.413 | 0.350 | -0.753 | 0.388 |
| JOINT-LAG | 52.766 | 278 | 121/157 | -8.199 | -1.522 | -0.473 | -2.468 | -0.352 |
| JOINT-INVERSE | 56.430 | 14 | 3/11 | -1.585 | -0.499 | 0.466 | -0.413 | 0.661 |
| RANK-JOINT | 52.064 | 307 | 133/174 | -8.895 | -1.585 | -0.373 | -2.933 | 0.000 |
| RANK-MARG | 53.299 | 242 | 106/136 | -7.450 | -1.399 | -0.549 | 0.000 | -0.485 |
| RANK-EUCLID | 52.064 | 307 | 133/174 | -8.895 | -1.585 | -0.373 | -2.933 | 0.000 |
| RANK-LAG | 52.190 | 306 | 133/173 | -8.803 | -1.496 | 0.000 | -2.711 | 0.000 |
| RANK-INVERSE | 57.362 | 0 | 0/0 | 0.000 | 0.661 | 1.459 | 0.625 | 1.507 |

Oracle joint ternarisé 75.165 %, joint rangs 75.615 % ; non prédictif.

## Conclusion

La suppression de la quantification dissocie les géométries qui produisaient les mêmes décisions en 2018, sans gain robuste. En 2019, RANK-EUCLID dépasse LAST (borne +1,053 pp), mais non le joint ternarisé ou le témoin retardé suivant les bornes jumelées. En 2020–21, les seuils sélectionnés atteignent 100 % du vote pour joint et euclidien, 307 bascules ; cela dégrade davantage que le joint quantifié. La nouvelle géométrie améliore la finesse du score, pas le transport du lien avec la cible. Aucun bras promu. Réserve 2022–26 fermée. Tester une nouvelle structure de token plutôt que répéter la recherche de seuils sur ce masque.
