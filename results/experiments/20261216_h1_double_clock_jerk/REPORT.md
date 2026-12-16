# H+1 — Synchroniser les courbures à deux horloges ne bat pas le déphasage

| Précision directionnelle équilibrée | 2020 | 2021 |
|---|---:|---:|
| CUT | 56,830 % | 53,807 % |
| Courbures marginales | 55,661 % | 53,147 % |
| + accord des courbures aux mêmes positions | 55,599 % | 53,502 % |
| Témoin à horloge 3 h déphasée de deux positions | 56,072 % | 53,604 % |

La phase réelle change le code dans 4 128 et 4 208 heures face au témoin, pour 104 classes observées des deux côtés. Elle perd face au témoin −0,473 puis −0,102 point. Face à CUT : −1,232 [−2,211 ; −0,457] puis −0,305 [−1,213 ; +0,534] point, avec plus de dégradations que de réparations (496/602 puis 904/932). Brier aussi plus élevé que CUT et que le témoin. Les deux courbures sont dérivées des mêmes clôtures : aucune information externe n'a été ajoutée. Pas de promotion.

26 279 initialisations, 8 760 observations actives chaque année. Fixture de collision de marges, invariance multiplicative en prix et causalité du parent vérifiées ; tolérance de zéro numérique 1e-12 pour les logs. `PYTHONPATH=. OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python check.py parent.py loader.py` depuis racine des données gelées avec chemins adaptés. Empreinte du pack H1 ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546, parents vérifiés dans le code. Réserve fermée.