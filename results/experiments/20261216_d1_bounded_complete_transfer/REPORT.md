# J+1 — Produire plus de jetons complets ne prédit pas mieux le BTC

| Précision directionnelle équilibrée | 2020 (366 jours) | 2021 (365 jours) |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Signe du jour | 57,765 % | 51,751 % |
| Alphabet complet, fermeture causale bornée | 58,390 % | 49,491 % |
| Alphabet complet, coupe fixe 4 heures | 58,844 % | 52,300 % |
| Même fermeture après rotation de 8 h | 56,323 % | 51,095 % |

Le nombre plafonné diffère du fixe sur 156/366 et 138/365 jours (champ phase_changed), mais la fermeture causale perd face au fixe les deux années : −0,454 [−4,754 ; +3,909] puis −2,809 [−6,474 ; +1,324] points (IC mensuels). Elle bat la rotation en 2020 seulement. Le Brier est aussi moins bon que celui du fixe sur les deux lots. Face à TWIN, 39 corrections et 36 dégradations puis 14 et 36. La propriété structurelle du découpage ne suffit donc pas pour le transfert. Pas de promotion ni recherche de meilleure durée sur ces lots.

1 075 origines d'initialisation, toutes les dates de test actives. Précontrôle UTC sur trois dates et fixture passée. Rejouer depuis la racine des données gelées : `PYTHONPATH=. OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python check.py parent.py loader.py`, chemins adaptés au rangement ; épinglage vérifié dans le script. Corpus H1 pré-2022 (empreinte numérique ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546). Réserve fermée.