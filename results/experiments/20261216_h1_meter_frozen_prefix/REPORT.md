# H+1 — La pulsation apprise sur le début ne donne pas une meilleure direction

| Précision directionnelle équilibrée | 2020 | 2021 |
|---|---:|---:|
| CUT | 56,830 % | 53,807 % |
| Période et prochain accent seuls | 56,045 % | 53,869 % |
| + tenue de la phase dans le demi-bloc suivant | 56,263 % | 53,436 % |
| Témoin à phase décalée | 56,427 % | 53,026 % |

L'écart réel-témoin change de signe (−0,164 puis +0,409), malgré 4 139 et 3 881 différences de token, et un vocabulaire identique réel/témoin, 70 puis 68 codes. Face à CUT : −0,567 [−1,203 ; +0,015] et −0,371 [−1,373 ; +0,540] point ; Brier plus mauvais les deux années. Pas de promotion. Le « prochain accent » encode le rythme au bord du fragment fermé, pas le signe réel de la cible ni une promesse de phase exploitable dans l’heure encore inconnue.

26 279 origines initiales, 8 760 actives par année. Fixture de changement d'alignement sans modifier les marges, mutation de réponses futures du parent passée. `PYTHONPATH=. OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python check.py parent.py loader.py` depuis racine des données gelées avec chemins adaptés. Empreinte du pack H1 ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546, parents vérifiés dans le code. Réserve fermée.