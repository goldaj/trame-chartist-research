# H+1 — La chiralité d'un bloc de six heures ne dépasse pas CUT

| Précision directionnelle équilibrée | 2020 | 2021 |
|---|---:|---:|
| CUT | 56,830 % | 53,807 % |
| Histogramme | 56,015 % | 52,870 % |
| Forme sans phase ni orientation | 56,094 % | 53,649 % |
| Forme orientée sans phase | 56,177 % | 53,441 % |
| Miroirs locaux témoins | 55,988 % | 53,281 % |

L'orientation réelle bat les miroirs de +0,189 puis +0,160 point, mais n'aide pas face à la forme sans orientation dans les deux lots (+0,083 puis −0,209 point), et reste sous CUT. Son Brier est plus mauvais que celui de CUT (0,24545 vs 0,24424 ; 0,24905 vs 0,24822). Vocabulaire observé 259/260 dans les deux bras d'orientation, contre 183/184 formes non orientées ; le témoin change l'orientation sur 2 166 et 2 290 heures (champ hérité changed_by_rotation : **miroir local, pas rotation**). Il serait incorrect de conclure à un effet directionnel à partir de la seule amélioration face au miroir. Pas de promotion.

26 279 origines d'initialisation, 8 760 actives par année. Fixture de chiralité et causalité du parent vérifiées. `PYTHONPATH=. OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python check.py parent.py loader.py` depuis la racine des données gelées, chemins adaptés. Empreinte du pack H1 ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546, parents vérifiés dans le code. Réserve fermée.