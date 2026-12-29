# Contrôle de masse des épisodes J+1

Protocole fixé avant calcul. 96 scores, dont 48 bras identiques aux témoins du lot précédent (rejoués sur mêmes origines), deux exécutions identiques, 4180 fixtures et 116 contrôles de préfixe. CAL inutilisée; pas de réserve 2022–26. Les masses sont contrôlées séparément par classe TRAIN, sans accès aux cibles TEST. Les comparaisons sont appariées.

## Résultat

**NORMALIZED reproduit exactement EPISODE et SHRINK reproduit exactement ORIGIN au niveau des décisions dans les 24 cas famille × fenêtre.** Aucune inversion décisionnelle des 10 228 paires d'origines par comparaison (2 557 × 4). L'effet de pondération intra-classe ne disparaît donc pas lorsque la masse de chaque classe est rétablie; la simple réduction de masse n'explique pas le résultat directionnel de ce lot. Ce n'est pas une égalité des probabilités, ni une preuve que le lissage ne joue jamais de rôle. Il reste impossible d'identifier une orientation stable de LAST : le poids épisode retourne toutes les décisions en 2015, 2016, 2017, 2019. En 2020–21 FULL NORMALIZED 57,316 % contre SHRINK 46,388 % (+10,927 pp, borne +6,730), mais LAST 57,362 %, 8 réparations de hausse et 7 dommages de non-hausse, borne -0,636 pp. Aucune promotion.

| Fenêtre | Famille/bras | BA % | Δ LAST pp | Borne 5% pp | R/D | Δ SHRINK pp | Borne SHRINK pp | Changements vs EPISODE | Changements vs ORIGIN |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|
| 2015–2015 | LAST-ORIGIN | 44.059 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | 365 | 0 |
| 2015–2015 | LAST-EPISODE | 55.941 | 11.882 | 3.356 | 204/161 | 11.882 | 3.356 | 0 | 365 |
| 2015–2015 | LAST-NORMALIZED | 55.941 | 11.882 | 3.356 | 204/161 | 11.882 | 3.356 | 0 | 365 |
| 2015–2015 | LAST-SHRINK | 44.059 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | 365 | 0 |
| 2015–2015 | COUNT-ORIGIN | 55.274 | 11.215 | 4.540 | 139/100 | 0.000 | 0.000 | 121 | 0 |
| 2015–2015 | COUNT-EPISODE | 56.174 | 12.115 | 3.831 | 202/158 | 0.900 | -4.247 | 0 | 121 |
| 2015–2015 | COUNT-NORMALIZED | 56.174 | 12.115 | 3.831 | 202/158 | 0.900 | -4.247 | 0 | 121 |
| 2015–2015 | COUNT-SHRINK | 55.274 | 11.215 | 4.540 | 139/100 | 0.000 | 0.000 | 121 | 0 |
| 2015–2015 | LAST-LEN-BAG-ORIGIN | 49.611 | 5.552 | -0.063 | 77/56 | 0.000 | 0.000 | 232 | 0 |
| 2015–2015 | LAST-LEN-BAG-EPISODE | 55.941 | 11.882 | 3.356 | 204/161 | 6.330 | 0.633 | 0 | 232 |
| 2015–2015 | LAST-LEN-BAG-NORMALIZED | 55.941 | 11.882 | 3.356 | 204/161 | 6.330 | 0.633 | 0 | 232 |
| 2015–2015 | LAST-LEN-BAG-SHRINK | 49.611 | 5.552 | -0.063 | 77/56 | 0.000 | 0.000 | 232 | 0 |
| 2015–2015 | LAST-FULL-ORIGIN | 50.209 | 6.150 | 0.500 | 94/71 | 0.000 | 0.000 | 183 | 0 |
| 2015–2015 | LAST-FULL-EPISODE | 53.964 | 9.905 | 1.653 | 192/156 | 3.755 | -1.581 | 0 | 183 |
| 2015–2015 | LAST-FULL-NORMALIZED | 53.964 | 9.905 | 1.653 | 192/156 | 3.755 | -1.581 | 0 | 183 |
| 2015–2015 | LAST-FULL-SHRINK | 50.209 | 6.150 | 0.500 | 94/71 | 0.000 | 0.000 | 183 | 0 |
| 2016–2016 | LAST-ORIGIN | 46.932 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | 366 | 0 |
| 2016–2016 | LAST-EPISODE | 53.068 | 6.136 | -0.944 | 190/176 | 6.136 | -0.944 | 0 | 366 |
| 2016–2016 | LAST-NORMALIZED | 53.068 | 6.136 | -0.944 | 190/176 | 6.136 | -0.944 | 0 | 366 |
| 2016–2016 | LAST-SHRINK | 46.932 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | 366 | 0 |
| 2016–2016 | COUNT-ORIGIN | 54.954 | 8.022 | 2.702 | 118/94 | 0.000 | 0.000 | 125 | 0 |
| 2016–2016 | COUNT-EPISODE | 54.716 | 7.784 | 1.513 | 180/157 | -0.238 | -3.862 | 0 | 125 |
| 2016–2016 | COUNT-NORMALIZED | 54.716 | 7.784 | 1.513 | 180/157 | -0.238 | -3.862 | 0 | 125 |
| 2016–2016 | COUNT-SHRINK | 54.954 | 8.022 | 2.702 | 118/94 | 0.000 | 0.000 | 125 | 0 |
| 2016–2016 | LAST-LEN-BAG-ORIGIN | 47.280 | 0.348 | -3.412 | 42/35 | 0.000 | 0.000 | 289 | 0 |
| 2016–2016 | LAST-LEN-BAG-EPISODE | 53.068 | 6.136 | -0.944 | 190/176 | 5.788 | 0.523 | 0 | 289 |
| 2016–2016 | LAST-LEN-BAG-NORMALIZED | 53.068 | 6.136 | -0.944 | 190/176 | 5.788 | 0.523 | 0 | 289 |
| 2016–2016 | LAST-LEN-BAG-SHRINK | 47.280 | 0.348 | -3.412 | 42/35 | 0.000 | 0.000 | 289 | 0 |
| 2016–2016 | LAST-FULL-ORIGIN | 48.810 | 1.877 | -2.605 | 54/43 | 0.000 | 0.000 | 256 | 0 |
| 2016–2016 | LAST-FULL-EPISODE | 51.319 | 4.386 | -2.785 | 180/173 | 2.509 | -2.343 | 0 | 256 |
| 2016–2016 | LAST-FULL-NORMALIZED | 51.319 | 4.386 | -2.785 | 180/173 | 2.509 | -2.343 | 0 | 256 |
| 2016–2016 | LAST-FULL-SHRINK | 48.810 | 1.877 | -2.605 | 54/43 | 0.000 | 0.000 | 256 | 0 |
| 2017–2017 | LAST-ORIGIN | 53.403 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | 365 | 0 |
| 2017–2017 | LAST-EPISODE | 46.597 | -6.807 | -12.337 | 164/201 | -6.807 | -12.337 | 0 | 365 |
| 2017–2017 | LAST-NORMALIZED | 46.597 | -6.807 | -12.337 | 164/201 | -6.807 | -12.337 | 0 | 365 |
| 2017–2017 | LAST-SHRINK | 53.403 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | 365 | 0 |
| 2017–2017 | COUNT-ORIGIN | 49.180 | -4.224 | -10.027 | 99/115 | 0.000 | 0.000 | 143 | 0 |
| 2017–2017 | COUNT-EPISODE | 46.458 | -6.945 | -12.489 | 159/198 | -2.721 | -7.430 | 0 | 143 |
| 2017–2017 | COUNT-NORMALIZED | 46.458 | -6.945 | -12.489 | 159/198 | -2.721 | -7.430 | 0 | 143 |
| 2017–2017 | COUNT-SHRINK | 49.180 | -4.224 | -10.027 | 99/115 | 0.000 | 0.000 | 143 | 0 |
| 2017–2017 | LAST-LEN-BAG-ORIGIN | 48.625 | -4.778 | -10.692 | 69/93 | 0.000 | 0.000 | 203 | 0 |
| 2017–2017 | LAST-LEN-BAG-EPISODE | 46.597 | -6.807 | -12.337 | 164/201 | -2.029 | -7.029 | 0 | 203 |
| 2017–2017 | LAST-LEN-BAG-NORMALIZED | 46.597 | -6.807 | -12.337 | 164/201 | -2.029 | -7.029 | 0 | 203 |
| 2017–2017 | LAST-LEN-BAG-SHRINK | 48.625 | -4.778 | -10.692 | 69/93 | 0.000 | 0.000 | 203 | 0 |
| 2017–2017 | LAST-FULL-ORIGIN | 49.102 | -4.302 | -9.845 | 84/105 | 0.000 | 0.000 | 172 | 0 |
| 2017–2017 | LAST-FULL-EPISODE | 45.675 | -7.728 | -13.072 | 160/201 | -3.427 | -7.240 | 0 | 172 |
| 2017–2017 | LAST-FULL-NORMALIZED | 45.675 | -7.728 | -13.072 | 160/201 | -3.427 | -7.240 | 0 | 172 |
| 2017–2017 | LAST-FULL-SHRINK | 49.102 | -4.302 | -9.845 | 84/105 | 0.000 | 0.000 | 172 | 0 |
| 2018–2018 | LAST-ORIGIN | 55.632 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | 0 | 0 |
| 2018–2018 | LAST-EPISODE | 55.632 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | 0 | 0 |
| 2018–2018 | LAST-NORMALIZED | 55.632 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | 0 | 0 |
| 2018–2018 | LAST-SHRINK | 55.632 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | 0 | 0 |
| 2018–2018 | COUNT-ORIGIN | 51.347 | -4.285 | -7.594 | 40/55 | 0.000 | 0.000 | 88 | 0 |
| 2018–2018 | COUNT-EPISODE | 55.321 | -0.311 | -0.937 | 3/4 | 3.974 | 0.524 | 0 | 88 |
| 2018–2018 | COUNT-NORMALIZED | 55.321 | -0.311 | -0.937 | 3/4 | 3.974 | 0.524 | 0 | 88 |
| 2018–2018 | COUNT-SHRINK | 51.347 | -4.285 | -7.594 | 40/55 | 0.000 | 0.000 | 88 | 0 |
| 2018–2018 | LAST-LEN-BAG-ORIGIN | 51.326 | -4.306 | -9.272 | 105/120 | 0.000 | 0.000 | 225 | 0 |
| 2018–2018 | LAST-LEN-BAG-EPISODE | 55.632 | 0.000 | 0.000 | 0/0 | 4.306 | -0.504 | 0 | 225 |
| 2018–2018 | LAST-LEN-BAG-NORMALIZED | 55.632 | 0.000 | 0.000 | 0/0 | 4.306 | -0.504 | 0 | 225 |
| 2018–2018 | LAST-LEN-BAG-SHRINK | 51.326 | -4.306 | -9.272 | 105/120 | 0.000 | 0.000 | 225 | 0 |
| 2018–2018 | LAST-FULL-ORIGIN | 51.041 | -4.591 | -8.763 | 106/123 | 0.000 | 0.000 | 222 | 0 |
| 2018–2018 | LAST-FULL-EPISODE | 56.491 | 0.859 | -0.014 | 5/2 | 5.450 | 0.910 | 0 | 222 |
| 2018–2018 | LAST-FULL-NORMALIZED | 56.491 | 0.859 | -0.014 | 5/2 | 5.450 | 0.910 | 0 | 222 |
| 2018–2018 | LAST-FULL-SHRINK | 51.041 | -4.591 | -8.763 | 106/123 | 0.000 | 0.000 | 222 | 0 |
| 2019–2019 | LAST-ORIGIN | 48.995 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | 365 | 0 |
| 2019–2019 | LAST-EPISODE | 51.005 | 2.010 | -7.022 | 186/179 | 2.010 | -7.022 | 0 | 365 |
| 2019–2019 | LAST-NORMALIZED | 51.005 | 2.010 | -7.022 | 186/179 | 2.010 | -7.022 | 0 | 365 |
| 2019–2019 | LAST-SHRINK | 48.995 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | 365 | 0 |
| 2019–2019 | COUNT-ORIGIN | 50.239 | 1.244 | -5.216 | 116/113 | 0.000 | 0.000 | 134 | 0 |
| 2019–2019 | COUNT-EPISODE | 51.022 | 2.027 | -6.950 | 185/178 | 0.783 | -3.668 | 0 | 134 |
| 2019–2019 | COUNT-NORMALIZED | 51.022 | 2.027 | -6.950 | 185/178 | 0.783 | -3.668 | 0 | 134 |
| 2019–2019 | COUNT-SHRINK | 50.239 | 1.244 | -5.216 | 116/113 | 0.000 | 0.000 | 134 | 0 |
| 2019–2019 | LAST-LEN-BAG-ORIGIN | 51.869 | 2.874 | -2.128 | 69/59 | 0.000 | 0.000 | 237 | 0 |
| 2019–2019 | LAST-LEN-BAG-EPISODE | 51.005 | 2.010 | -7.022 | 186/179 | -0.864 | -9.336 | 0 | 237 |
| 2019–2019 | LAST-LEN-BAG-NORMALIZED | 51.005 | 2.010 | -7.022 | 186/179 | -0.864 | -9.336 | 0 | 237 |
| 2019–2019 | LAST-LEN-BAG-SHRINK | 51.869 | 2.874 | -2.128 | 69/59 | 0.000 | 0.000 | 237 | 0 |
| 2019–2019 | LAST-FULL-ORIGIN | 50.325 | 1.330 | -2.632 | 67/62 | 0.000 | 0.000 | 231 | 0 |
| 2019–2019 | LAST-FULL-EPISODE | 51.787 | 2.792 | -5.623 | 185/175 | 1.462 | -5.852 | 0 | 231 |
| 2019–2019 | LAST-FULL-NORMALIZED | 51.787 | 2.792 | -5.623 | 185/175 | 1.462 | -5.852 | 0 | 231 |
| 2019–2019 | LAST-FULL-SHRINK | 50.325 | 1.330 | -2.632 | 67/62 | 0.000 | 0.000 | 231 | 0 |
| 2020–2021 | LAST-ORIGIN | 57.362 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | 0 | 0 |
| 2020–2021 | LAST-EPISODE | 57.362 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | 0 | 0 |
| 2020–2021 | LAST-NORMALIZED | 57.362 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | 0 | 0 |
| 2020–2021 | LAST-SHRINK | 57.362 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | 0 | 0 |
| 2020–2021 | COUNT-ORIGIN | 52.992 | -4.369 | -7.871 | 99/133 | 0.000 | 0.000 | 232 | 0 |
| 2020–2021 | COUNT-EPISODE | 57.362 | 0.000 | 0.000 | 0/0 | 4.369 | 1.056 | 0 | 232 |
| 2020–2021 | COUNT-NORMALIZED | 57.362 | 0.000 | 0.000 | 0/0 | 4.369 | 1.056 | 0 | 232 |
| 2020–2021 | COUNT-SHRINK | 52.992 | -4.369 | -7.871 | 99/133 | 0.000 | 0.000 | 232 | 0 |
| 2020–2021 | LAST-LEN-BAG-ORIGIN | 47.182 | -10.180 | -14.571 | 174/240 | 0.000 | 0.000 | 414 | 0 |
| 2020–2021 | LAST-LEN-BAG-EPISODE | 57.362 | 0.000 | 0.000 | 0/0 | 10.180 | 5.706 | 0 | 414 |
| 2020–2021 | LAST-LEN-BAG-NORMALIZED | 57.362 | 0.000 | 0.000 | 0/0 | 10.180 | 5.706 | 0 | 414 |
| 2020–2021 | LAST-LEN-BAG-SHRINK | 47.182 | -10.180 | -14.571 | 174/240 | 0.000 | 0.000 | 414 | 0 |
| 2020–2021 | LAST-FULL-ORIGIN | 46.388 | -10.973 | -15.044 | 168/237 | 0.000 | 0.000 | 390 | 0 |
| 2020–2021 | LAST-FULL-EPISODE | 57.316 | -0.046 | -0.636 | 8/7 | 10.927 | 6.730 | 0 | 390 |
| 2020–2021 | LAST-FULL-NORMALIZED | 57.316 | -0.046 | -0.636 | 8/7 | 10.927 | 6.730 | 0 | 390 |
| 2020–2021 | LAST-FULL-SHRINK | 46.388 | -10.973 | -15.044 | 168/237 | 0.000 | 0.000 | 390 | 0 |

Les nombres de scores ne sont pas un nombre d'hypothèses indépendantes. Les résultats incluent les masses TRAIN et les réparations/dommages par classe dans metrics.json. Décision : conserver ce contrôle comme test de méthode; rechercher une règle causale d'orientation au lieu de sélectionner rétrospectivement les épisodes.
