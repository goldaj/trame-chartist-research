# Transition de label lors du retour dans une cellule J+1

**Résultat négatif.** 60 scores et 12 replays parent (12/12 BA identiques). Deux exécutions identiques, 9447 ms et 8987 ms, FNV des agrégats 6c4892d2fb5d7a1c. 26825 fixtures héritées, 116 préfixes des caractéristiques, 188 vérifications nouvelles (128 états / 60 préfixes). Réserve 2022–2026 fermée. Enregistrement avant calcul : 85951c80bc99faf02d48e62cea45d0ac7cc53893.

Le dernier label déjà clôturé d'une même cellule est une information temporelle différente de la décision gelée et du CUSUM. Il change l'état à chaque retour sans apprendre sur le test. La table est estimée TRAIN, support par classe sur TRAIN/CAL. GLOBAL-LAST est un témoin redondant : le label global précédent est précisément le signe de la bougie à la clôture actuelle, déjà présent dans LAST ajusté (et, sur ces fenêtres, décisions strictement identiques au témoin CELL).

| Fenêtre | Partition | Règle | BA % | Support | R/D vs LAST | Δ borne basse vs LAST (pp) | vs COUNT8 | vs CELL | Changements vs CELL |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | COUNT8 | CELL | 55.258 | 357/365 | 138/99 | 5.098 | -0.273 | 0.000 | 0 |
| 2015 | COUNT8 | LAST-RETURN | 56.638 | 277/365 | 143/98 | 6.209 | -0.689 | -0.656 | 32 |
| 2015 | COUNT8 | PAIR-RETURN | 55.441 | 93/365 | 144/104 | 5.255 | -1.180 | -1.149 | 11 |
| 2015 | COUNT8 | SEVENTH-RETURN | 55.555 | 241/365 | 120/81 | 6.531 | -2.765 | -2.732 | 36 |
| 2015 | COUNT8 | GLOBAL-LAST | 55.258 | 357/365 | 138/99 | 5.098 | -0.273 | 0.000 | 0 |
| 2015 | COMPACT | CELL | 49.907 | 310/365 | 65/45 | 1.569 | -10.603 | 0.000 | 0 |
| 2015 | COMPACT | LAST-RETURN | 48.015 | 243/365 | 68/53 | -0.540 | -12.290 | -5.113 | 63 |
| 2015 | COMPACT | PAIR-RETURN | 53.430 | 166/365 | 97/64 | 3.614 | -6.366 | 0.151 | 51 |
| 2015 | COMPACT | SEVENTH-RETURN | 47.832 | 261/365 | 72/58 | -0.760 | -12.185 | -4.321 | 52 |
| 2015 | COMPACT | GLOBAL-LAST | 49.907 | 310/365 | 65/45 | 1.569 | -10.603 | 0.000 | 0 |
| 2016 | COUNT8 | CELL | 51.145 | 339/366 | 99/91 | -0.537 | -6.059 | 0.000 | 0 |
| 2016 | COUNT8 | LAST-RETURN | 52.244 | 234/366 | 87/73 | -0.180 | -6.598 | -1.932 | 46 |
| 2016 | COUNT8 | PAIR-RETURN | 51.850 | 159/366 | 93/81 | -0.137 | -6.609 | -1.754 | 42 |
| 2016 | COUNT8 | SEVENTH-RETURN | 51.987 | 267/366 | 81/75 | 0.802 | -5.979 | -1.194 | 34 |
| 2016 | COUNT8 | GLOBAL-LAST | 51.145 | 339/366 | 99/91 | -0.537 | -6.059 | 0.000 | 0 |
| 2016 | COMPACT | CELL | 50.385 | 318/366 | 59/49 | -0.909 | -8.705 | 0.000 | 0 |
| 2016 | COMPACT | LAST-RETURN | 50.485 | 282/366 | 65/48 | -1.110 | -7.673 | -3.036 | 45 |
| 2016 | COMPACT | PAIR-RETURN | 51.007 | 196/366 | 67/53 | -0.349 | -7.912 | -1.165 | 12 |
| 2016 | COMPACT | SEVENTH-RETURN | 50.513 | 277/366 | 73/59 | -0.931 | -8.285 | -1.748 | 24 |
| 2016 | COMPACT | GLOBAL-LAST | 50.385 | 318/366 | 59/49 | -0.909 | -8.705 | 0.000 | 0 |
| 2017 | COUNT8 | CELL | 48.088 | 322/365 | 81/105 | -11.110 | -3.217 | 0.000 | 0 |
| 2017 | COUNT8 | LAST-RETURN | 48.778 | 280/365 | 62/90 | -9.411 | -3.099 | -1.741 | 34 |
| 2017 | COUNT8 | PAIR-RETURN | 48.118 | 122/365 | 65/94 | -10.218 | -4.349 | -2.699 | 27 |
| 2017 | COUNT8 | SEVENTH-RETURN | 45.737 | 291/365 | 62/99 | -12.989 | -5.984 | -4.538 | 25 |
| 2017 | COUNT8 | GLOBAL-LAST | 48.088 | 322/365 | 81/105 | -11.110 | -3.217 | 0.000 | 0 |
| 2017 | COMPACT | CELL | 56.090 | 320/365 | 73/66 | -2.188 | 0.585 | 0.000 | 0 |
| 2017 | COMPACT | LAST-RETURN | 55.047 | 287/365 | 73/64 | -3.562 | -0.531 | -3.304 | 30 |
| 2017 | COMPACT | PAIR-RETURN | 55.368 | 155/365 | 77/75 | -2.629 | 0.097 | -2.127 | 13 |
| 2017 | COMPACT | SEVENTH-RETURN | 54.832 | 273/365 | 74/65 | -3.561 | 0.292 | -3.800 | 34 |
| 2017 | COMPACT | GLOBAL-LAST | 56.090 | 320/365 | 73/66 | -2.188 | 0.585 | 0.000 | 0 |
| 2018 | COUNT8 | CELL | 53.808 | 349/365 | 37/43 | -5.635 | 0.827 | 0.000 | 0 |
| 2018 | COUNT8 | LAST-RETURN | 53.724 | 188/365 | 45/51 | -6.270 | 0.128 | -1.459 | 16 |
| 2018 | COUNT8 | PAIR-RETURN | 56.591 | 57/365 | 38/34 | -3.192 | 3.241 | 1.321 | 22 |
| 2018 | COUNT8 | SEVENTH-RETURN | 53.808 | 192/365 | 37/43 | -5.635 | 0.827 | 0.000 | 0 |
| 2018 | COUNT8 | GLOBAL-LAST | 53.808 | 349/365 | 37/43 | -5.635 | 0.827 | 0.000 | 0 |
| 2018 | COMPACT | CELL | 49.950 | 272/365 | 63/83 | -12.303 | -6.479 | 0.000 | 0 |
| 2018 | COMPACT | LAST-RETURN | 50.562 | 224/365 | 70/88 | -12.026 | -6.193 | -0.611 | 12 |
| 2018 | COMPACT | PAIR-RETURN | 49.950 | 40/365 | 63/83 | -12.303 | -6.479 | 0.000 | 0 |
| 2018 | COMPACT | SEVENTH-RETURN | 50.324 | 243/365 | 63/82 | -12.208 | -5.934 | -3.563 | 57 |
| 2018 | COMPACT | GLOBAL-LAST | 49.950 | 272/365 | 63/83 | -12.303 | -6.479 | 0.000 | 0 |
| 2019 | COUNT8 | CELL | 49.690 | 315/365 | 104/103 | -5.535 | -2.518 | 0.000 | 0 |
| 2019 | COUNT8 | LAST-RETURN | 50.736 | 269/365 | 92/88 | -4.329 | -2.572 | -1.159 | 27 |
| 2019 | COUNT8 | PAIR-RETURN | 51.002 | 114/365 | 93/88 | -3.829 | -1.632 | -0.611 | 26 |
| 2019 | COUNT8 | SEVENTH-RETURN | 49.440 | 274/365 | 85/86 | -4.679 | -3.504 | -2.368 | 36 |
| 2019 | COUNT8 | GLOBAL-LAST | 49.690 | 315/365 | 104/103 | -5.535 | -2.518 | 0.000 | 0 |
| 2019 | COMPACT | CELL | 50.804 | 311/365 | 79/74 | -3.438 | -5.004 | 0.000 | 0 |
| 2019 | COMPACT | LAST-RETURN | 51.719 | 269/365 | 58/49 | -1.305 | -4.053 | -2.184 | 46 |
| 2019 | COMPACT | PAIR-RETURN | 48.760 | 126/365 | 84/86 | -4.793 | -6.899 | -4.474 | 35 |
| 2019 | COMPACT | SEVENTH-RETURN | 48.295 | 244/365 | 77/81 | -6.344 | -7.134 | -5.710 | 49 |
| 2019 | COMPACT | GLOBAL-LAST | 50.804 | 311/365 | 79/74 | -3.438 | -5.004 | 0.000 | 0 |
| 2020–21 | COUNT8 | CELL | 53.020 | 687/731 | 95/128 | -8.160 | -0.634 | 0.000 | 0 |
| 2020–21 | COUNT8 | LAST-RETURN | 51.194 | 596/731 | 143/188 | -10.770 | -4.336 | -4.173 | 108 |
| 2020–21 | COUNT8 | PAIR-RETURN | 51.957 | 175/731 | 108/152 | -9.297 | -2.519 | -2.352 | 37 |
| 2020–21 | COUNT8 | SEVENTH-RETURN | 50.259 | 610/731 | 153/207 | -11.829 | -5.264 | -5.250 | 137 |
| 2020–21 | COUNT8 | GLOBAL-LAST | 53.020 | 687/731 | 95/128 | -8.160 | -0.634 | 0.000 | 0 |
| 2020–21 | COMPACT | CELL | 50.005 | 608/731 | 123/180 | -11.318 | -6.432 | 0.000 | 0 |
| 2020–21 | COMPACT | LAST-RETURN | 49.174 | 608/731 | 163/219 | -13.119 | -7.589 | -2.896 | 79 |
| 2020–21 | COMPACT | PAIR-RETURN | 51.503 | 181/731 | 97/137 | -9.217 | -4.929 | -0.219 | 69 |
| 2020–21 | COMPACT | SEVENTH-RETURN | 51.196 | 567/731 | 151/187 | -10.886 | -5.377 | -1.144 | 139 |
| 2020–21 | COMPACT | GLOBAL-LAST | 50.005 | 608/731 | 123/180 | -11.318 | -6.432 | 0.000 | 0 |

**Lecture :** COUNT8 LAST-RETURN récent 51,194% contre CELL 53,020%, LAST 57,362%, 108 décisions changées contre CELL, borne −4,173 points. COMPACT PAIR-RETURN recent 51,503% contre CELL 50,005%, 69 changements, borne −0,219 contre CELL et −9,217 contre LAST. Le meilleur score véritable est COUNT8 LAST-RETURN 2015 (56,638%) et ne passe ni COUNT8 ni CELL selon les bornes. 9/60 bornes positives LAST, 0 positives LAST et COUNT8 ensemble, 0 ≥60%. Aucun transport. Le support conjoint restreint davantage la mémoire à deux labels ; cette expérience n'établit pas l'indépendance des labels dans une cellule ni l'impossibilité d'un autre modèle. Ne pas retuner les retards ou la longueur de mémoire sur ces observations.
