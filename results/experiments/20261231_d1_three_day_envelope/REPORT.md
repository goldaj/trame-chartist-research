# J+1 — enveloppe causale de trois séances

**Non promu.** Les trois codes échouent à dépasser de façon robuste les deux témoins. Le meilleur score réel est ACCEPT 2017 (53,894 %), non transporté. Le plafond double maximum est 58,137 %, obtenu par un nul, et aucun plafond double ni score n'atteint 60 %. On ne relance pas les seuils.

[Protocole préenregistré](PROTOCOL.md) · [Code](run.js) · [Agrégats](aggregates.json). Gel `499da2d8a81b76db3cd06833d9cfd2192d4c7661`. Données BTC/USD Bitstamp D1 strictement avant 2022 ; TRAIN/CAL/DEV historiques, réserve fermée. 48 évaluations ou rejeux : 12/12 parités exactes LAST/COUNT8, 36 nouveaux scores (18 réels et 18 rotations). Pas de nouveau modèle au-delà de ces codes. Les prix et prévisions par origine ne sont pas publiés. CUT/TWIN ne sont pas reconstruits.

## Résultats, mêmes dates et origines

| DEV | Code | BA % | Borne absolue % | Borne vs LAST pp | Borne vs COUNT pp | Borne vs rotation pp | R/D vs LAST | Support TRAIN/CAL | Plafond double % |
|---|---|---:|---:|---:|---:|---:|---|---:|---:|
| 2015 | LAST | 44,059 | — | — | — | — | — | — | — |
| 2015 | COUNT8 | 55,274 | — | — | — | — | — | — | — |
| 2015 | ENV3-PRESSURE | 51,902 | 48,263 | 2,644 | -8,672 | -1,742 | 95/67 | 365/365 | 57,355 |
| 2015 | ENV3-PRESSURE-ROT | 48,015 | 44,023 | 0,218 | -13,317 | -9,293 | 73/58 | 365/365 | 57,073 |
| 2015 | ENV3-ACCEPT | 49,525 | 44,620 | -0,731 | -10,895 | -6,782 | 83/64 | 348/365 | 56,174 |
| 2015 | ENV3-ACCEPT-ROT | 50,640 | 46,818 | 2,331 | -9,940 | -4,163 | 82/58 | 349/365 | 55,543 |
| 2015 | ENV3-REJECT | 46,781 | 43,491 | -0,818 | -13,811 | -8,288 | 41/33 | 350/365 | 55,944 |
| 2015 | ENV3-REJECT-ROT | 49,991 | 46,248 | -0,220 | -10,438 | -1,943 | 69/48 | 348/365 | 56,772 |
| 2016 | LAST | 46,932 | — | — | — | — | — | — | — |
| 2016 | COUNT8 | 54,954 | — | — | — | — | — | — | — |
| 2016 | ENV3-PRESSURE | 51,071 | 47,591 | -0,130 | -9,252 | -3,095 | 74/58 | 366/366 | 54,853 |
| 2016 | ENV3-PRESSURE-ROT | 50,742 | 47,549 | -0,422 | -9,420 | -4,156 | 73/57 | 366/366 | 57,885 |
| 2016 | ENV3-ACCEPT | 49,084 | 45,285 | -1,980 | -11,459 | -9,497 | 83/84 | 339/366 | 55,632 |
| 2016 | ENV3-ACCEPT-ROT | 52,995 | 48,067 | 1,829 | -8,887 | -1,399 | 52/39 | 355/366 | 57,390 |
| 2016 | ENV3-REJECT | 48,709 | 44,466 | -0,727 | -11,903 | -1,837 | 35/22 | 350/366 | 54,505 |
| 2016 | ENV3-REJECT-ROT | 47,353 | 44,426 | -1,768 | -11,925 | -4,613 | 36/46 | 355/366 | 56,804 |
| 2017 | LAST | 53,403 | — | — | — | — | — | — | — |
| 2017 | COUNT8 | 49,180 | — | — | — | — | — | — | — |
| 2017 | ENV3-PRESSURE | 51,820 | 48,869 | -5,340 | -2,303 | -3,410 | 76/88 | 365/365 | 58,041 |
| 2017 | ENV3-PRESSURE-ROT | 50,637 | 45,923 | -8,642 | -5,021 | -6,082 | 115/134 | 365/365 | 56,581 |
| 2017 | ENV3-ACCEPT | 53,894 | 49,024 | -4,356 | -2,570 | 3,173 | 79/82 | 326/365 | 56,458 |
| 2017 | ENV3-ACCEPT-ROT | 44,708 | 40,089 | -14,021 | -12,166 | -14,740 | 85/126 | 327/365 | 57,182 |
| 2017 | ENV3-REJECT | 49,074 | 45,731 | -8,716 | -6,080 | -9,169 | 88/97 | 345/365 | 54,431 |
| 2017 | ENV3-REJECT-ROT | 53,694 | 49,315 | -3,914 | -2,079 | -0,259 | 56/58 | 342/365 | 54,601 |
| 2018 | LAST | 55,632 | — | — | — | — | — | — | — |
| 2018 | COUNT8 | 51,347 | — | — | — | — | — | — | — |
| 2018 | ENV3-PRESSURE | 49,222 | 44,410 | -11,532 | -7,515 | -7,711 | 66/90 | 365/365 | 55,753 |
| 2018 | ENV3-PRESSURE-ROT | 50,936 | 46,673 | -9,053 | -5,827 | -4,563 | 45/62 | 365/365 | 56,491 |
| 2018 | ENV3-ACCEPT | 50,545 | 47,163 | -9,163 | -4,574 | -0,410 | 37/56 | 365/365 | 56,738 |
| 2018 | ENV3-ACCEPT-ROT | 47,552 | 43,373 | -13,262 | -8,812 | -6,582 | 74/103 | 355/365 | 56,491 |
| 2018 | ENV3-REJECT | 50,003 | 46,077 | -11,134 | -6,158 | -1,359 | 100/120 | 325/365 | 55,864 |
| 2018 | ENV3-REJECT-ROT | 47,309 | 42,624 | -14,632 | -8,836 | -7,200 | 74/105 | 332/365 | 55,632 |
| 2019 | LAST | 48,995 | — | — | — | — | — | — | — |
| 2019 | COUNT8 | 50,239 | — | — | — | — | — | — | — |
| 2019 | ENV3-PRESSURE | 47,267 | 42,852 | -8,395 | -8,174 | -9,065 | 93/99 | 332/365 | 53,961 |
| 2019 | ENV3-PRESSURE-ROT | 51,420 | 46,331 | -3,914 | -3,628 | -1,461 | 83/75 | 365/365 | 54,646 |
| 2019 | ENV3-ACCEPT | 50,455 | 46,412 | -4,649 | -4,555 | -7,169 | 100/96 | 351/365 | 54,644 |
| 2019 | ENV3-ACCEPT-ROT | 51,931 | 48,108 | -0,634 | -4,131 | -4,368 | 72/65 | 354/365 | 56,075 |
| 2019 | ENV3-REJECT | 48,514 | 44,117 | -5,246 | -8,071 | -6,566 | 86/87 | 345/365 | 56,772 |
| 2019 | ENV3-REJECT-ROT | 50,675 | 46,370 | -4,786 | -5,568 | -3,213 | 85/78 | 338/365 | 52,218 |
| 2020–21 | LAST | 57,362 | — | — | — | — | — | — | — |
| 2020–21 | COUNT8 | 52,992 | — | — | — | — | — | — | — |
| 2020–21 | ENV3-PRESSURE | 52,094 | 49,509 | -9,161 | -4,428 | -3,141 | 164/195 | 731/731 | 57,362 |
| 2020–21 | ENV3-PRESSURE-ROT | 52,229 | 49,957 | -8,626 | -4,005 | -3,188 | 146/173 | 731/731 | 57,791 |
| 2020–21 | ENV3-ACCEPT | 51,460 | 48,847 | -9,923 | -5,272 | -4,757 | 147/193 | 668/731 | 57,846 |
| 2020–21 | ENV3-ACCEPT-ROT | 53,142 | 50,354 | -7,781 | -3,600 | -1,532 | 90/115 | 687/731 | 58,137 |
| 2020–21 | ENV3-REJECT | 53,228 | 50,245 | -7,933 | -3,503 | -0,475 | 159/180 | 649/731 | 57,420 |
| 2020–21 | ENV3-REJECT-ROT | 50,552 | 48,439 | -10,612 | -5,648 | -5,789 | 127/157 | 651/731 | 57,362 |

## Interprétation et limites

- REJECT 2020–21 : 53,228 % contre LAST 57,362 %, COUNT8 52,992 %, rotation 50,552 %. 159 réparations et 180 détériorations vs LAST ; classe 0 47/108, classe 1 112/72. Gain ponctuel vs rotation 2,676 pp, borne -0,475 pp, contre LAST -7,933 et COUNT -3,503 pp. Support double 649/731 ; plafond rétrospectif libre 57,766 puis 57,420 %. ACCEPT récent 51,460 %, pression 52,094 % ; le décompte de franchissements ne rétablit pas la précision directionnelle.
- ACCEPT 2017 53,894 %, rotation 44,708 %, borne +3,173 pp contre rotation mais -4,356 LAST et -2,570 COUNT. Seul résultat réel positif contre son nul sur 18. Le nul préserve les triplets légaux, mais pas toute leur dépendance intertemporelle ; une supériorité au nul ne prouve pas une source causale stable. 4/36 bornes positives LAST, 0 COUNT, 0 conjointes ; 0 alias exact LAST.
- PRESSURE récente : 731/731 support double et plafond égal à LAST malgré 359 décisions modifiées. Ce n'est pas principalement un manque d'occurrences ; la partition ne sépare pas assez les corrections. Pas d'ajout de filtre en fonction de DEV. Les trois codes combinent direction précédente et contraste des excursions ; les observations ne sont pas indépendantes et ne doivent pas être extrapolées à d'autres actifs.
- Contrôles effectués : 525 géométries, 6561 séquences, distinctions rotation 4041/3673/2909, 116 préfixes, deux reprises identiques (~2,302 et 2,330 s), FNV des agrégats `e9c73d85a6877788`, parité 12/12. Cible t+1 sans données t+1 dans les features. Les scores absolus/écarts et plafonds sont descriptifs, bootstrap par blocs sans garantie externe.

Conclusion : rejeter le contraste temporel fixe de l'enveloppe sur trois jours. Conserver les diagnostics de classe et examiner une autre représentation, sans ajuster les seuils.
