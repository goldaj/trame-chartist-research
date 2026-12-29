# Pondération de la magnitude pour les mêmes tokens J+1

Protocole [gelé](PROTOCOL.md) avant calcul, commit 8940c03416950465ea4c5c138c67561351ae5d13. Deux replays identiques (3,964 s et 3,910 s), hash entrée et préfixes vérifiés, 3 632 origines causales. 60 évaluations (12 témoins correspondants aux précédents lots, 48 bras pondérés). BA %, bornes en points, réparations/pertes et changements vs LAST.

| An début | N TRAIN | N test | Bras | BA | Borne vs LAST | vs COUNT | R/P | Changements |
|---:|---:|---:|---|---:|---:|---:|---:|---:|
| 2015 | 710 | 365 | LAST | 44.059 | 0.000 | -17.382 | 0/0 | 0 |
| 2015 | 710 | 365 | COUNT8 | 55.274 | 4.540 | 0.000 | 139/100 | 239 |
| 2015 | 710 | 365 | LAST-MEAN | 44.059 | 0.000 | -17.382 | 0/0 | 0 |
| 2015 | 710 | 365 | COUNT-MEAN | 55.427 | 4.679 | -2.855 | 127/85 | 212 |
| 2015 | 710 | 365 | LAST-CLIP | 44.059 | 0.000 | -17.382 | 0/0 | 0 |
| 2015 | 710 | 365 | COUNT-CLIP | 52.900 | 2.376 | -4.661 | 109/77 | 186 |
| 2015 | 710 | 365 | LAST-RANKMAG | 50.000 | 1.678 | -9.152 | 102/75 | 177 |
| 2015 | 710 | 365 | COUNT-RANKMAG | 55.427 | 4.679 | -2.855 | 127/85 | 212 |
| 2015 | 710 | 365 | LAST-EVENTMED | 50.000 | 1.678 | -9.152 | 102/75 | 177 |
| 2015 | 710 | 365 | COUNT-EVENTMED | 54.066 | 4.675 | -4.203 | 109/71 | 180 |
| 2016 | 1075 | 366 | LAST | 46.932 | 0.000 | -13.006 | 0/0 | 0 |
| 2016 | 1075 | 366 | COUNT8 | 54.954 | 2.702 | 0.000 | 118/94 | 212 |
| 2016 | 1075 | 366 | LAST-MEAN | 46.932 | 0.000 | -13.006 | 0/0 | 0 |
| 2016 | 1075 | 366 | COUNT-MEAN | 51.914 | 0.212 | -6.835 | 69/55 | 124 |
| 2016 | 1075 | 366 | LAST-CLIP | 46.932 | 0.000 | -13.006 | 0/0 | 0 |
| 2016 | 1075 | 366 | COUNT-CLIP | 51.914 | 0.212 | -6.835 | 69/55 | 124 |
| 2016 | 1075 | 366 | LAST-RANKMAG | 46.932 | 0.000 | -13.006 | 0/0 | 0 |
| 2016 | 1075 | 366 | COUNT-RANKMAG | 51.383 | -1.069 | -6.932 | 89/71 | 160 |
| 2016 | 1075 | 366 | LAST-EVENTMED | 50.000 | -0.472 | -8.451 | 95/61 | 156 |
| 2016 | 1075 | 366 | COUNT-EVENTMED | 51.383 | -1.069 | -6.932 | 89/71 | 160 |
| 2017 | 1440 | 365 | LAST | 46.597 | 0.000 | -7.243 | 0/0 | 0 |
| 2017 | 1440 | 365 | COUNT8 | 49.180 | -3.029 | 0.000 | 86/65 | 151 |
| 2017 | 1440 | 365 | LAST-MEAN | 53.403 | 0.168 | -1.412 | 201/164 | 365 |
| 2017 | 1440 | 365 | COUNT-MEAN | 50.838 | -0.397 | -2.020 | 125/101 | 226 |
| 2017 | 1440 | 365 | LAST-CLIP | 50.000 | 0.084 | -3.515 | 135/82 | 217 |
| 2017 | 1440 | 365 | COUNT-CLIP | 51.546 | -0.336 | 0.450 | 108/73 | 181 |
| 2017 | 1440 | 365 | LAST-RANKMAG | 50.000 | 0.084 | -3.515 | 135/82 | 217 |
| 2017 | 1440 | 365 | COUNT-RANKMAG | 48.504 | -3.739 | -1.538 | 86/67 | 153 |
| 2017 | 1440 | 365 | LAST-EVENTMED | 50.000 | 0.084 | -3.515 | 135/82 | 217 |
| 2017 | 1440 | 365 | COUNT-EVENTMED | 50.318 | -1.273 | -2.340 | 110/78 | 188 |
| 2018 | 1806 | 365 | LAST | 55.632 | 0.000 | 0.961 | 0/0 | 0 |
| 2018 | 1806 | 365 | COUNT8 | 51.347 | -7.594 | 0.000 | 40/55 | 95 |
| 2018 | 1806 | 365 | LAST-MEAN | 44.368 | -17.693 | -11.998 | 162/203 | 365 |
| 2018 | 1806 | 365 | COUNT-MEAN | 51.864 | -8.401 | -2.762 | 103/116 | 219 |
| 2018 | 1806 | 365 | LAST-CLIP | 50.000 | -8.847 | -4.151 | 78/102 | 180 |
| 2018 | 1806 | 365 | COUNT-CLIP | 53.576 | -6.147 | -0.015 | 73/81 | 154 |
| 2018 | 1806 | 365 | LAST-RANKMAG | 50.000 | -8.847 | -4.151 | 78/102 | 180 |
| 2018 | 1806 | 365 | COUNT-RANKMAG | 53.498 | -5.520 | 0.811 | 40/47 | 87 |
| 2018 | 1806 | 365 | LAST-EVENTMED | 50.000 | -8.847 | -4.151 | 78/102 | 180 |
| 2018 | 1806 | 365 | COUNT-EVENTMED | 54.325 | -6.116 | -1.191 | 100/104 | 204 |
| 2019 | 2171 | 365 | LAST | 48.995 | 0.000 | -7.324 | 0/0 | 0 |
| 2019 | 2171 | 365 | COUNT8 | 50.239 | -5.216 | 0.000 | 116/113 | 229 |
| 2019 | 2171 | 365 | LAST-MEAN | 48.995 | 0.000 | -7.324 | 0/0 | 0 |
| 2019 | 2171 | 365 | COUNT-MEAN | 49.409 | -4.938 | -6.369 | 70/69 | 139 |
| 2019 | 2171 | 365 | LAST-CLIP | 48.995 | 0.000 | -7.324 | 0/0 | 0 |
| 2019 | 2171 | 365 | COUNT-CLIP | 49.132 | -4.936 | -4.699 | 85/82 | 167 |
| 2019 | 2171 | 365 | LAST-RANKMAG | 50.000 | -3.511 | -3.325 | 93/84 | 177 |
| 2019 | 2171 | 365 | COUNT-RANKMAG | 48.415 | -6.652 | -4.811 | 106/107 | 213 |
| 2019 | 2171 | 365 | LAST-EVENTMED | 50.000 | -3.511 | -3.325 | 93/84 | 177 |
| 2019 | 2171 | 365 | COUNT-EVENTMED | 48.415 | -6.652 | -4.811 | 106/107 | 213 |
| 2020 | 2536 | 731 | LAST | 57.362 | 0.000 | 1.056 | 0/0 | 0 |
| 2020 | 2536 | 731 | COUNT8 | 52.992 | -7.871 | 0.000 | 99/133 | 232 |
| 2020 | 2536 | 731 | LAST-MEAN | 42.638 | -20.933 | -15.222 | 315/416 | 731 |
| 2020 | 2536 | 731 | COUNT-MEAN | 51.392 | -10.751 | -4.550 | 170/206 | 376 |
| 2020 | 2536 | 731 | LAST-CLIP | 42.638 | -20.933 | -15.222 | 315/416 | 731 |
| 2020 | 2536 | 731 | COUNT-CLIP | 52.076 | -9.675 | -3.426 | 162/191 | 353 |
| 2020 | 2536 | 731 | LAST-RANKMAG | 50.000 | -10.466 | -5.618 | 190/208 | 398 |
| 2020 | 2536 | 731 | COUNT-RANKMAG | 52.076 | -9.675 | -3.426 | 162/191 | 353 |
| 2020 | 2536 | 731 | LAST-EVENTMED | 50.000 | -10.466 | -5.618 | 190/208 | 398 |
| 2020 | 2536 | 731 | COUNT-EVENTMED | 48.822 | -14.000 | -8.129 | 224/283 | 507 |

## Conclusions

- La pondération ne transporte pas la direction. LAST-MEAN inverse exactement les 365 décisions de 2017 (53,403 % contre 46,597), les 365 de 2018 (44,368 % contre 55,632) et les 731 récentes (42,638 % contre 57,362). 315 réparations contre 416 pertes récentes, borne −20,933 pp. Clip à q90 ne change pas cette inversion récente. Les deux objectifs magnitude et direction sont distincts.
- COUNT-MEAN 2015 vaut 55,427 vs COUNT8 55,274 (borne −2,855 pp), et 2017 50,838, sous les deux en borne. COUNT-CLIP 2017 : 51,546 %, borne +0,450 contre COUNT8, mais −0,336 contre LAST. Pas un gain robuste.
- LAST-RANKMAG et LAST-EVENTMED dégénèrent en décisions constantes à 50 % sur plusieurs fenêtres. La pondération de l'événement de grande amplitude n'aide pas la direction à J+1 ; COUNT-EVENTMED récent 48,822 %, 224 réparations/283 pertes. Ce ne sont pas des témoins de rentabilité, et nous n'évaluons pas ici la prévision de l'amplitude elle-même.
- Aucun bras pondéré positif en borne contre les deux témoins. Ne pas sélectionner après résultats ni confondre un meilleur rendement moyen conditionnel avec un meilleur prochain token directionnel. Réserve fermée ; TWIN non apparié, aucun objectif confirmé.
