# J+1 — Le moment des contractions de fourchette ne bat pas le témoin

| Précision directionnelle équilibrée | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Signe du jour seul | 57,765 % | 51,751 % |
| + compte des contractions face à la même heure de la veille | 55,744 % | 53,102 % |
| + première ou deuxième moitié dominante | 54,111 % | 53,183 % |
| Témoin rotation de huit heures | 54,262 % | 54,226 % |

Le code temporel diffère du témoin sur 258/366 et 261/365 jours, mais fait moins bien les deux années. Face au simple compte, −1,633 [−5,412 ; +1,717] puis +0,081 [−4,106 ; +4,642] point. Face à TWIN, 33 réparations/43 dégradations puis 28/37. Brier plus mauvais que le compte seul les deux années. Pas de preuve qu'une contraction précoce/tardive améliore la prédiction.

Précontrôle UTC local sur trois dates et fixture ordre/amplitude réussis. 1 075 origines d'initialisation, toutes les dates actives, pas d'ouverture de la réserve. Rejeu depuis les données gelées : `PYTHONPATH=. OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python check.py parent.py loader.py`, chemins adaptés au rangement ; épinglage vérifié dans le script. Corpus H1 pré-2022 (empreinte numérique ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546).