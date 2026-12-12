# J+1 : le SOFR 2019 ne se transfère pas en 2020
Correcteurs calibrés avant le 11 juin 2019, aucun réajustement en 2020. 366 jours appariés, 352 admissibles (242 éditions), 14 replis TWIN.

| Variante | BA 2020 | S1 | S2 | Corrections / dégradations |
|---|---:|---:|---:|---:|
| TWIN | 56,652 % | 57,509 % | 55,903 % | — |
| Taux médian | 50,691 % | 51,728 % | 50,000 % | 66/115 |
| Queue | 55,421 % | 57,411 % | 54,266 % | 10/17 |
| IQR, primaire | 55,501 % | 56,870 % | 54,315 % | 18/29 |
| IQR retardé cinq éditions | 57,409 % | 58,324 % | 56,498 % | 10/5 |
| Horloge/âge | 55,099 % | 54,868 % | 55,010 % | 14/22 |

IQR primaire −1,151 point (IC apparié mensuel 95 % [−4,030 ; +1,720]). Le témoin retardé a le meilleur point brut (+0,757), mais [−1,064 ; +2,294] et cinq corrections nettes seulement. Ne pas promouvoir le retard. Pour le taux médian, 352/352 vecteurs admissibles dépassent trois unités du dénominateur d'échelle TRAIN sur au moins une dimension, et 288 probabilités saturent à 0 ou 1 après combinaison : Brier 0,530256 vs 0,243257 pour TWIN. Cela motive un futur contrôle d'extrapolation appris sur TRAIN, pas de réajustement sur 2020. Pas de preuve d'une cause du changement de régime ni d'un avantage prédictif.

Rejouer `OPENBLAS_NUM_THREADS=1 python /chemin/check.py SOFR_2019.json SOFR_2020.json` avec helpers de calendrier [2019](../20261212_world_sofr_calendar_2019/check.py) et [2020](../20261212_world_sofr_calendar_2020/check.py) renommés `cal19.py` et `cal20.py`, mêmes helpers TWIN/métriques que l'essai parent. Précontrôle UTC local passé et réserve 2022–26 fermée.
