# J+1 · Témoin OLDER strictement disjoint : sensibilité du décodeur à la frontière

[Protocole](PROTOCOL.md) préenregistré à `d1668ab590027f848b294834f826bf9964c0c1ac`. FNV des données pré-2022, 65 536 couples, 116 préfixes, deux replays JSON exacts (11654 et 12412 ms). 72/72 BA du parent reproduites exactement, écart maximal 0 ; 18 nouvelles, 90 évaluations. Même convention de cible, cohortes et bootstrap 30 jours. Chaque alphabet ALIGN a 46 codes réalisables sur 54 dans les fixtures. Les épelles disjointes portent sur les **indices des expansions** ; elles ne rendent pas les observations OHLCV sous-jacentes indépendantes (expansions successives partagent la barre frontière).

Dans le parent, OLDER était i−14..i−7 : le dernier indice recouvre le premier indice du mot courant. DISJOINT utilise i−15..i−8, sans recouvrement des indices d'expansion. Ce changement est motivé par la concordance H1/J1 et non par les scores. Les deux têtes croisées conservent le fit TRAIN. Les 12/12 comparaisons à fit fixe respectent la borne des bascules au nombre de codes TEST changés.

| Fenêtre | Codes TRAIN changés | Codes TEST changés | Bascules avec tête chevauchante fixe | Bascules avec tête disjointe fixe |
|---|---:|---:|---:|---:|
| 2015 | 664 | 336/365 | 157 | 188 |
| 2016 | 1017 | 352/366 | 180 | 210 |
| 2017 | 1353 | 342/365 | 161 | 200 |
| 2018 | 1705 | 343/365 | 178 | 192 |
| 2019 | 2047 | 351/365 | 185 | 169 |
| 2020–21 | 2390 | 695/731 | 352 | 375 |

## 2015

| Bras | BA % | R/D vs LAST | Borne vs LAST pp | vs OLDER | vs DISJOINT |
|---|---:|---:|---:|---:|---:|
| LAST | 44.059 | 0/0 | 0.000 | -12.033 | -7.825 |
| COUNTS | 50.242 | 99/76 | 0.915 | -5.464 | -1.335 |
| ALIGN-OLDER | 49.461 | 91/71 | -1.925 | 0.000 | -2.852 |
| ALIGN-DISJOINT | 46.434 | 87/79 | -2.932 | -8.546 | 0.000 |
| OVERLAPFIT-DISJOINT | 51.405 | 93/66 | 1.871 | -4.497 | 0.248 |
| DISJOINTFIT-OVERLAP | 45.721 | 94/88 | -4.834 | -11.265 | -7.707 |

## 2016

| Bras | BA % | R/D vs LAST | Borne vs LAST pp | vs OLDER | vs DISJOINT |
|---|---:|---:|---:|---:|---:|
| LAST | 46.932 | 0/0 | 0.000 | -9.681 | -6.350 |
| COUNTS | 52.170 | 78/65 | -0.093 | -2.706 | -1.277 |
| ALIGN-OLDER | 50.211 | 103/101 | -2.403 | 0.000 | -3.782 |
| ALIGN-DISJOINT | 47.802 | 85/90 | -4.062 | -8.468 | 0.000 |
| OVERLAPFIT-DISJOINT | 52.051 | 99/91 | -0.837 | -3.877 | -2.359 |
| DISJOINTFIT-OVERLAP | 48.608 | 86/89 | -2.186 | -6.696 | -4.494 |

## 2017

| Bras | BA % | R/D vs LAST | Borne vs LAST pp | vs OLDER | vs DISJOINT |
|---|---:|---:|---:|---:|---:|
| LAST | 53.403 | 0/0 | 0.000 | -0.343 | 1.545 |
| COUNTS | 46.231 | 68/94 | -11.253 | -7.329 | -5.281 |
| ALIGN-OLDER | 48.840 | 87/111 | -9.079 | 0.000 | -2.164 |
| ALIGN-DISJOINT | 46.966 | 75/109 | -11.048 | -5.968 | 0.000 |
| OVERLAPFIT-DISJOINT | 46.382 | 95/132 | -12.671 | -7.241 | -6.765 |
| DISJOINTFIT-OVERLAP | 51.158 | 87/107 | -6.361 | -2.494 | -1.208 |

## 2018

| Bras | BA % | R/D vs LAST | Borne vs LAST pp | vs OLDER | vs DISJOINT |
|---|---:|---:|---:|---:|---:|
| LAST | 55.632 | 0/0 | 0.000 | 0.781 | 1.814 |
| COUNTS | 49.144 | 93/116 | -13.175 | -8.324 | -6.850 |
| ALIGN-OLDER | 50.604 | 72/90 | -9.336 | 0.000 | -4.447 |
| ALIGN-DISJOINT | 49.908 | 85/105 | -9.702 | -6.073 | 0.000 |
| OVERLAPFIT-DISJOINT | 53.945 | 75/81 | -5.488 | -1.954 | -0.689 |
| DISJOINTFIT-OVERLAP | 47.789 | 76/104 | -12.853 | -8.224 | -7.314 |

## 2019

| Bras | BA % | R/D vs LAST | Borne vs LAST pp | vs OLDER | vs DISJOINT |
|---|---:|---:|---:|---:|---:|
| LAST | 48.995 | 0/0 | 0.000 | -11.644 | -4.939 |
| COUNTS | 52.799 | 85/72 | -1.205 | -7.457 | -1.440 |
| ALIGN-OLDER | 55.127 | 113/91 | 0.880 | 0.000 | 0.359 |
| ALIGN-DISJOINT | 48.630 | 76/77 | -5.383 | -12.237 | 0.000 |
| OVERLAPFIT-DISJOINT | 49.228 | 110/109 | -6.914 | -11.736 | -6.184 |
| DISJOINTFIT-OVERLAP | 45.407 | 69/81 | -9.095 | -14.869 | -9.893 |

## 2020–21

| Bras | BA % | R/D vs LAST | Borne vs LAST pp | vs OLDER | vs DISJOINT |
|---|---:|---:|---:|---:|---:|
| LAST | 57.362 | 0/0 | 0.000 | 0.229 | 4.005 |
| COUNTS | 53.599 | 147/175 | -7.947 | -4.430 | 0.579 |
| ALIGN-OLDER | 53.581 | 130/156 | -7.462 | 0.000 | 0.969 |
| ALIGN-DISJOINT | 49.305 | 181/226 | -12.154 | -7.998 | 0.000 |
| OVERLAPFIT-DISJOINT | 50.265 | 101/153 | -9.971 | -6.740 | -2.257 |
| DISJOINTFIT-OVERLAP | 48.242 | 162/218 | -13.362 | -9.110 | -4.866 |

## Verdict

Le résultat local OLDER 2019 (55,127 %, borne +0,880 pp vs LAST 48,995 %) ne survit pas à la convention strictement précédente : DISJOINT 48,630 % et borne −5,383 pp. Les croisements ne restaurent pas le gain (49,228 et 45,407 %). Sur 731 jours récents, 695 codes TEST et 2 390 codes TRAIN diffèrent ; à tête fixe 352 et 375 décisions changent, et le DISJOINT ajusté donne 49,305 % contre OLDER 53,581 % et LAST 57,362 %. Les deux effets, émission et fit, sont présents. Ce n'est pas la suppression isolée d'une seule expansion : le mot est décalé dans son ensemble, par convention. 2015 OVERLAPFIT-DISJOINT 51,405 % est en gain local vs LAST mais sous COUNT8 55,274 %, pas de transport. Ne pas sélectionner le recouvrement par les scores. Aucun bras promu. Réserve fermée. [Agrégats](metrics.json).
