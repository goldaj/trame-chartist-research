# Déplacement des bornes au jour suivant — transfert H1→J1

Protocole [gelé](PROTOCOL.md), commit dfabcf607a8118ef4b6bbc4becfc0b7676c54980; deux replays identiques (4,188 s puis 4,132 s mesurés dans le calcul hébergé). Hash FNV d'entrée vérifié ; 3 632 origines causales. Les six fenêtres respectent la même chauffe et année inutilisée que le lot magnitude J1. 60 évaluations uniques. BA %, bornes en points, réparations/pertes vs LAST.

| An début | N TRAIN | N test | Bras | BA | Borne vs LAST | vs COUNT | R/P | Masque |
|---:|---:|---:|---|---:|---:|---:|---:|---:|
| 2015 | 710 | 365 | LAST | 44.059 | 0.000 | -17.382 | 0/0 | — |
| 2015 | 710 | 365 | COUNT8 | 55.274 | 4.540 | 0.000 | 139/100 | — |
| 2015 | 710 | 365 | BOUNDARIES | 44.706 | -3.980 | -15.664 | 40/38 | — |
| 2015 | 710 | 365 | DOMINANCE | 44.754 | -2.553 | -15.619 | 28/27 | — |
| 2015 | 710 | 365 | RELATION | 47.713 | -1.423 | -12.470 | 37/25 | — |
| 2015 | 710 | 365 | AGREE | 44.754 | -2.553 | -15.619 | 28/27 | — |
| 2015 | 710 | 365 | GAPREL | 50.724 | 1.258 | -8.844 | 76/51 | — |
| 2015 | 710 | 365 | BOUNDARY-LAG | 50.639 | 2.309 | -8.544 | 72/49 | — |
| 2015 | 710 | 365 | DISAGREE-ROUTER | 44.473 | -3.690 | -15.263 | 36/35 | 108/365 |
| 2015 | 710 | 365 | CONTAIN-ROUTER | 48.296 | -0.568 | -11.327 | 46/31 | 112/365 |
| 2016 | 1075 | 366 | LAST | 46.932 | 0.000 | -13.006 | 0/0 | — |
| 2016 | 1075 | 366 | COUNT8 | 54.954 | 2.702 | 0.000 | 118/94 | — |
| 2016 | 1075 | 366 | BOUNDARIES | 48.205 | -0.533 | -11.275 | 16/11 | — |
| 2016 | 1075 | 366 | DOMINANCE | 45.485 | -4.202 | -14.424 | 20/33 | — |
| 2016 | 1075 | 366 | RELATION | 49.084 | 0.000 | -10.639 | 15/7 | — |
| 2016 | 1075 | 366 | AGREE | 45.485 | -4.202 | -14.424 | 20/33 | — |
| 2016 | 1075 | 366 | GAPREL | 50.275 | -0.730 | -9.942 | 98/94 | — |
| 2016 | 1075 | 366 | BOUNDARY-LAG | 49.194 | -2.554 | -9.912 | 52/47 | — |
| 2016 | 1075 | 366 | DISAGREE-ROUTER | 44.313 | -5.862 | -14.872 | 26/37 | 101/366 |
| 2016 | 1075 | 366 | CONTAIN-ROUTER | 47.024 | -2.640 | -12.108 | 35/36 | 123/366 |
| 2017 | 1440 | 365 | LAST | 46.597 | 0.000 | -7.243 | 0/0 | — |
| 2017 | 1440 | 365 | COUNT8 | 49.180 | -3.029 | 0.000 | 86/65 | — |
| 2017 | 1440 | 365 | BOUNDARIES | 50.610 | -0.624 | -3.300 | 130/93 | — |
| 2017 | 1440 | 365 | DOMINANCE | 49.290 | -3.081 | -4.961 | 130/95 | — |
| 2017 | 1440 | 365 | RELATION | 48.077 | -2.281 | -6.377 | 114/81 | — |
| 2017 | 1440 | 365 | AGREE | 49.290 | -3.081 | -4.961 | 130/95 | — |
| 2017 | 1440 | 365 | GAPREL | 49.483 | -2.797 | -5.712 | 83/77 | — |
| 2017 | 1440 | 365 | BOUNDARY-LAG | 48.549 | -4.484 | -6.629 | 145/130 | — |
| 2017 | 1440 | 365 | DISAGREE-ROUTER | 48.547 | 0.000 | -5.137 | 16/8 | 82/365 |
| 2017 | 1440 | 365 | CONTAIN-ROUTER | 45.614 | -3.906 | -7.251 | 17/18 | 86/365 |
| 2018 | 1806 | 365 | LAST | 55.632 | 0.000 | 0.961 | 0/0 | — |
| 2018 | 1806 | 365 | COUNT8 | 51.347 | -7.594 | 0.000 | 40/55 | — |
| 2018 | 1806 | 365 | BOUNDARIES | 50.909 | -9.285 | -3.986 | 41/59 | — |
| 2018 | 1806 | 365 | DOMINANCE | 54.541 | -3.346 | -0.287 | 24/27 | — |
| 2018 | 1806 | 365 | RELATION | 54.926 | -3.489 | 0.806 | 14/16 | — |
| 2018 | 1806 | 365 | AGREE | 54.541 | -3.346 | -0.287 | 24/27 | — |
| 2018 | 1806 | 365 | GAPREL | 51.626 | -8.298 | -4.108 | 69/83 | — |
| 2018 | 1806 | 365 | BOUNDARY-LAG | 46.750 | -13.331 | -9.133 | 82/115 | — |
| 2018 | 1806 | 365 | DISAGREE-ROUTER | 54.224 | -2.919 | -0.158 | 9/14 | 107/365 |
| 2018 | 1806 | 365 | CONTAIN-ROUTER | 53.655 | -4.182 | 0.264 | 12/19 | 102/365 |
| 2019 | 2171 | 365 | LAST | 48.995 | 0.000 | -7.324 | 0/0 | — |
| 2019 | 2171 | 365 | COUNT8 | 50.239 | -5.216 | 0.000 | 116/113 | — |
| 2019 | 2171 | 365 | BOUNDARIES | 50.428 | -1.730 | -4.917 | 71/63 | — |
| 2019 | 2171 | 365 | DOMINANCE | 48.768 | -3.182 | -6.050 | 65/62 | — |
| 2019 | 2171 | 365 | RELATION | 50.173 | -2.139 | -4.379 | 47/44 | — |
| 2019 | 2171 | 365 | AGREE | 48.768 | -3.182 | -6.050 | 65/62 | — |
| 2019 | 2171 | 365 | GAPREL | 48.597 | -7.404 | -6.750 | 108/109 | — |
| 2019 | 2171 | 365 | BOUNDARY-LAG | 46.582 | -7.278 | -8.446 | 74/85 | — |
| 2019 | 2171 | 365 | DISAGREE-ROUTER | 50.589 | -2.455 | -3.273 | 39/34 | 111/365 |
| 2019 | 2171 | 365 | CONTAIN-ROUTER | 50.473 | -3.515 | -3.372 | 47/42 | 136/365 |
| 2020 | 2536 | 731 | LAST | 57.362 | 0.000 | 1.056 | 0/0 | — |
| 2020 | 2536 | 731 | COUNT8 | 52.992 | -7.871 | 0.000 | 99/133 | — |
| 2020 | 2536 | 731 | BOUNDARIES | 52.870 | -8.111 | -3.804 | 110/144 | — |
| 2020 | 2536 | 731 | DOMINANCE | 56.103 | -3.755 | -0.269 | 46/65 | — |
| 2020 | 2536 | 731 | RELATION | 54.935 | -4.033 | -1.213 | 24/48 | — |
| 2020 | 2536 | 731 | AGREE | 56.103 | -3.755 | -0.269 | 46/65 | — |
| 2020 | 2536 | 731 | GAPREL | 51.292 | -9.731 | -5.003 | 116/169 | — |
| 2020 | 2536 | 731 | BOUNDARY-LAG | 50.590 | -11.304 | -6.325 | 150/208 | — |
| 2020 | 2536 | 731 | DISAGREE-ROUTER | 56.400 | -2.696 | 0.974 | 26/36 | 211/731 |
| 2020 | 2536 | 731 | CONTAIN-ROUTER | 55.827 | -3.058 | 0.295 | 27/40 | 233/731 |

## Conclusions

- GAPREL et BOUNDARY-LAG dépassent LAST 2015 en borne (+1,258/+2,309 pp), mais COUNT8 vaut 55,274 % et les bornes contre lui restent fortement négatives. Leur plus haut point dans ce lot ne dépasse pas le témoin. En 2020–21 GAPREL tombe à 51,292 % contre LAST 57,362 (116R169P, borne −9,731). H1 avait également montré un gain non transporté.
- DOMINANCE et AGREE donnent les mêmes résultats, comme attendu pour une relabellisation bijective. RELATION n'est plus exactement LAST en journalier : 2016, 15R/7P et 2020–21, 24R/48P ; le changement de token est réel mais sans gain confirmé.
- Masques de désaccord et containment couvrent 211/731 et 233/731 sur la fenêtre récente ; routes 56,400 et 55,827 % vs LAST57,362, bornes −2,696/−3,058. La route apporte moins que le modèle simple avec davantage de changements qu'en H1. Aucun des 8 bras n'est positif en borne contre les deux témoins.
- Ne pas retuner ces variantes ; aucun résultat confirmé à 60 %, réserve 2022–26 fermée. TWIN est une comparaison descriptive non appariée. Pas de conclusion de rentabilité.
