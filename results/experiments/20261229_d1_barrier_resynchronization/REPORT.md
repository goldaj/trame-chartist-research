# Incertitude de l'ordre des touches et resynchronisation causale J+1

Préenregistré avant calcul, 65536 mots synthétiques, huit préfixes chacun, 116 contrôles de préfixe marché ; deux replays JSON identiques. Les barrières sont figées avant la fenêtre, à partir de la médiane des ranges précédents. Toute double touche est traitée conservativement comme non ordonnée ; même si certains OHLC pourraient forcer l'ordre, ils ne sont pas exploités dans ce test. Les deux états premier/dernier sont des ensembles de possibilités marginales, non une reconstruction de tick. Le marqueur de resynchronisation indique qu'une récupération a eu lieu dans la fenêtre et non nécessairement que le dernier état final est connu.

## 2015–2015 (365 origines ; TRAIN 698, inutilisé 365)

Double touche 8, récupération à un moment donné 7, dernier encore ambigu 1, premier ambigu mais dernier certain 4.

| Bras | BA % | R/D vs LAST | borne vs LAST pp | borne vs COUNT | borne vs touche | borne vs masque | borne vs naïf | borne vs retard |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 44.059 | 0/0 | 0.000 | -17.382 | -10.814 | 0.000 | -10.157 | -5.925 |
| COUNT | 55.274 | 139/100 | 4.540 | 0.000 | -0.545 | 4.540 | 0.023 | 2.511 |
| TOUCH-COUNT | 50.006 | 89/69 | 1.451 | -10.992 | -5.945 | 1.451 | -5.549 | -0.813 |
| AMBIG | 48.969 | 97/74 | 1.042 | -10.120 | -5.158 | 1.042 | -4.591 | -1.994 |
| LAST-TOUCH | 50.670 | 61/39 | 2.586 | -9.435 | 0.000 | 2.586 | -0.225 | -0.075 |
| FIRST-LAST | 50.308 | 93/70 | 0.526 | -11.083 | -3.771 | 0.526 | -3.206 | -2.263 |
| LAST-RESYNC | 50.072 | 57/37 | 2.028 | -9.934 | -1.474 | 2.028 | 0.000 | -0.536 |
| LAST-NAIVE | 50.072 | 57/37 | 2.028 | -9.934 | -1.474 | 2.028 | 0.000 | -0.536 |
| LAST-AMBIG | 44.059 | 0/0 | 0.000 | -17.382 | -10.814 | 0.000 | -10.157 | -5.925 |
| LAG-RESYNC | 46.915 | 45/36 | -0.513 | -14.022 | -7.786 | -0.513 | -7.337 | 0.000 |

Oracle union 98.039 %, non prédictif.

## 2016–2016 (366 origines ; TRAIN 1063, inutilisé 365)

Double touche 35, récupération à un moment donné 29, dernier encore ambigu 7, premier ambigu mais dernier certain 6.

| Bras | BA % | R/D vs LAST | borne vs LAST pp | borne vs COUNT | borne vs touche | borne vs masque | borne vs naïf | borne vs retard |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 46.932 | 0/0 | 0.000 | -13.006 | -9.844 | 0.000 | -6.932 | -5.002 |
| COUNT | 54.954 | 118/94 | 2.702 | 0.000 | -1.298 | 2.702 | 0.084 | 3.593 |
| TOUCH-COUNT | 51.319 | 94/87 | -0.960 | -7.377 | -3.722 | -0.960 | -3.595 | 0.021 |
| AMBIG | 50.760 | 93/106 | 0.280 | -8.785 | -4.128 | 0.280 | -3.111 | 0.088 |
| LAST-TOUCH | 51.236 | 93/77 | -1.526 | -8.508 | 0.000 | -1.526 | -2.985 | -0.544 |
| FIRST-LAST | 52.234 | 90/75 | -1.255 | -7.756 | -1.966 | -1.255 | -3.095 | 0.298 |
| LAST-RESYNC | 49.020 | 49/52 | -1.807 | -9.942 | -5.896 | -1.807 | -2.108 | -2.154 |
| LAST-NAIVE | 49.982 | 52/52 | -1.050 | -9.243 | -5.006 | -1.050 | 0.000 | -1.486 |
| LAST-AMBIG | 46.932 | 0/0 | 0.000 | -13.006 | -9.844 | 0.000 | -6.932 | -5.002 |
| LAG-RESYNC | 46.410 | 50/65 | -5.688 | -13.096 | -9.682 | -5.688 | -8.807 | 0.000 |

Oracle union 96.190 %, non prédictif.

## 2017–2017 (365 origines ; TRAIN 1428, inutilisé 366)

Double touche 48, récupération à un moment donné 41, dernier encore ambigu 7, premier ambigu mais dernier certain 9.

| Bras | BA % | R/D vs LAST | borne vs LAST pp | borne vs COUNT | borne vs touche | borne vs masque | borne vs naïf | borne vs retard |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 53.403 | 0/0 | 0.000 | -1.412 | -4.604 | -1.183 | -2.081 | -6.137 |
| COUNT | 49.180 | 99/115 | -10.027 | 0.000 | -9.523 | -7.235 | -8.979 | -10.568 |
| TOUCH-COUNT | 47.658 | 77/101 | -11.614 | -8.446 | -10.368 | -8.650 | -9.909 | -12.743 |
| AMBIG | 50.923 | 79/121 | -6.496 | -3.418 | -6.936 | 0.000 | -5.904 | -8.609 |
| LAST-TOUCH | 52.774 | 85/84 | -5.699 | -2.383 | 0.000 | -2.804 | -3.425 | -6.692 |
| FIRST-LAST | 52.282 | 81/84 | -6.835 | -3.263 | -3.142 | -3.679 | -3.982 | -7.839 |
| LAST-RESYNC | 47.674 | 55/78 | -10.071 | -6.518 | -11.352 | -7.155 | -8.260 | -13.892 |
| LAST-NAIVE | 52.617 | 32/48 | -3.822 | -2.092 | -4.012 | -2.049 | 0.000 | -7.314 |
| LAST-AMBIG | 50.248 | 77/121 | -7.054 | -4.292 | -7.561 | 0.000 | -6.442 | -9.162 |
| LAG-RESYNC | 54.955 | 87/77 | -3.462 | 0.849 | -1.965 | -0.342 | -3.017 | 0.000 |

Oracle union 100.000 %, non prédictif.

## 2018–2018 (365 origines ; TRAIN 1794, inutilisé 365)

Double touche 14, récupération à un moment donné 11, dernier encore ambigu 3, premier ambigu mais dernier certain 4.

| Bras | BA % | R/D vs LAST | borne vs LAST pp | borne vs COUNT | borne vs touche | borne vs masque | borne vs naïf | borne vs retard |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 55.632 | 0/0 | 0.000 | 0.961 | -3.188 | -1.143 | -3.559 | 4.023 |
| COUNT | 51.347 | 40/55 | -7.594 | 0.000 | -6.799 | -7.379 | -7.091 | -0.188 |
| TOUCH-COUNT | 50.309 | 79/97 | -10.452 | -5.848 | -9.401 | -9.478 | -9.750 | -1.178 |
| AMBIG | 48.687 | 81/103 | -10.801 | -6.330 | -10.013 | -10.059 | -10.240 | -1.955 |
| LAST-TOUCH | 55.130 | 39/42 | -4.402 | 0.398 | 0.000 | -4.064 | -1.437 | 3.103 |
| FIRST-LAST | 50.635 | 83/101 | -10.502 | -5.240 | -8.592 | -9.596 | -8.682 | -1.611 |
| LAST-RESYNC | 55.141 | 42/45 | -4.238 | 0.344 | -1.036 | -3.780 | -1.149 | 3.094 |
| LAST-NAIVE | 55.430 | 42/44 | -3.911 | 0.773 | -0.755 | -3.634 | 0.000 | 3.475 |
| LAST-AMBIG | 55.373 | 3/4 | -1.657 | 0.535 | -3.271 | 0.000 | -3.707 | 3.770 |
| LAG-RESYNC | 46.972 | 59/90 | -13.364 | -8.838 | -12.979 | -13.148 | -13.252 | 0.000 |

Oracle union 91.899 %, non prédictif.

## 2019–2019 (365 origines ; TRAIN 2159, inutilisé 365)

Double touche 43, récupération à un moment donné 39, dernier encore ambigu 4, premier ambigu mais dernier certain 9.

| Bras | BA % | R/D vs LAST | borne vs LAST pp | borne vs COUNT | borne vs touche | borne vs masque | borne vs naïf | borne vs retard |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 48.995 | 0/0 | 0.000 | -7.324 | -8.195 | -3.942 | -6.532 | -12.424 |
| COUNT | 50.239 | 116/113 | -5.216 | 0.000 | -5.778 | -1.518 | -3.813 | -9.248 |
| TOUCH-COUNT | 51.121 | 88/81 | -2.276 | -3.946 | -4.442 | -0.633 | -2.640 | -9.102 |
| AMBIG | 47.758 | 91/100 | -6.209 | -6.320 | -7.581 | 0.000 | -6.139 | -10.947 |
| LAST-TOUCH | 52.119 | 97/86 | -1.966 | -2.287 | 0.000 | 0.694 | 0.032 | -7.985 |
| FIRST-LAST | 53.017 | 95/80 | -0.549 | -0.874 | -1.934 | 1.568 | 0.583 | -7.141 |
| LAST-RESYNC | 49.958 | 86/83 | -4.471 | -4.377 | -4.227 | -1.890 | -0.781 | -10.383 |
| LAST-NAIVE | 50.224 | 86/82 | -4.291 | -3.950 | -3.845 | -1.658 | 0.000 | -10.180 |
| LAST-AMBIG | 47.758 | 91/100 | -6.209 | -6.320 | -7.581 | 0.000 | -6.139 | -10.947 |
| LAG-RESYNC | 55.459 | 93/70 | 0.132 | 0.348 | -1.609 | 4.225 | -0.114 | 0.000 |

Oracle union 94.415 %, non prédictif.

## 2020–2021 (731 origines ; TRAIN 2524, inutilisé 365)

Double touche 55, récupération à un moment donné 47, dernier encore ambigu 9, premier ambigu mais dernier certain 14.

| Bras | BA % | R/D vs LAST | borne vs LAST pp | borne vs COUNT | borne vs touche | borne vs masque | borne vs naïf | borne vs retard |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 57.362 | 0/0 | 0.000 | 1.056 | 3.313 | -1.000 | 3.160 | 0.061 |
| COUNT | 52.992 | 99/133 | -7.871 | 0.000 | -1.145 | -7.844 | -1.048 | -4.520 |
| TOUCH-COUNT | 47.713 | 153/222 | -14.691 | -9.534 | -7.276 | -14.481 | -7.217 | -11.243 |
| AMBIG | 50.113 | 126/204 | -10.597 | -6.106 | -4.096 | -10.407 | -4.312 | -7.389 |
| LAST-TOUCH | 51.251 | 105/131 | -9.448 | -4.729 | 0.000 | -9.459 | -1.568 | -6.391 |
| FIRST-LAST | 47.136 | 169/234 | -14.524 | -9.314 | -6.868 | -14.536 | -6.850 | -11.236 |
| LAST-RESYNC | 51.704 | 117/139 | -8.609 | -3.946 | -0.858 | -8.614 | -0.323 | -5.504 |
| LAST-NAIVE | 51.481 | 114/137 | -8.827 | -4.087 | -1.016 | -8.872 | 0.000 | -5.933 |
| LAST-AMBIG | 57.441 | 15/13 | -0.838 | 1.317 | 3.244 | 0.000 | 3.293 | 0.357 |
| LAG-RESYNC | 54.085 | 107/112 | -6.461 | -1.844 | -0.535 | -6.350 | -0.613 | 0.000 |

Oracle union 93.041 %, non prédictif.

## Conclusion

Sur 2020–21, 55/731 fenêtres comportent une double touche, 47 ont une récupération à un instant de leur histoire, 9 sont encore ambiguës au dernier point et 14 ont un premier état ambigu mais un dernier certain. La distinction existe réellement. Pourtant LAST-RESYNC 51,704 % reste sous LAST 57,362 %, proche du témoin naïf 51,481 % ; le masque seul LAST-AMBIG atteint 57,441 % (15R/13D, borne −0,838 pp). En 2019, le retard seul atteint 55,459 % (borne +0,132 vs LAST) mais échoue en 2020–21. FIRST-LAST 53,017 % en 2019 avec quelques bornes positives contre bras secondaires, mais −0,549 pp contre LAST et 47,136 % récent. Il faut donc conserver l'incertitude pour éviter l'hallucination de chronologie, pas comme preuve d'un signal supplémentaire. Aucun modèle promu. Prochaine étude : comparer le même état sur fenêtres où il est réellement distinct du témoin, avec cohorte globale et fréquence appariée, ou passer à un nouveau token. Réserve 2022–26 fermée.
