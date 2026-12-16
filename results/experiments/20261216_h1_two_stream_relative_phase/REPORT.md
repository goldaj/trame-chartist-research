# H+1 — Conserver le retard relatif prix-volume ne bat pas le déphasage

| Précision directionnelle équilibrée | 2020 | 2021 |
|---|---:|---:|
| CUT | 56,830 % | 53,807 % |
| Histogrammes marginaux | 55,853 % | 54,008 % |
| Formes à phases indépendantes | 55,874 % | 54,018 % |
| Forme conjointe, phase relative conservée | 56,338 % | 53,779 % |
| Forme conjointe, volume déphasé | 56,262 % | 54,094 % |

Le code conjoint modifie le token contre son témoin sur 4 671 et 4 965 des 8 760 heures. En 2020 il passe +0,076 point au-dessus du déphasage, en 2021 il perd −0,315 point. Face à CUT : −0,492 [−1,049 ; −0,023] puis −0,028 [−0,803 ; +0,788] point. Brier du code conjoint plus mauvais que CUT deux fois. Le vocabulaire conjoint possède 1 257/1 296 états observés face à 1 274/1 317 pour le témoin. Pas de preuve qu'encoder la phase relative améliore la direction ; une future version parcimonieuse et alimentée par une source distincte est une autre hypothèse, pas un réglage à faire sur ces scores.

Fixture invariant sous rotation commune, collision à phases indépendantes et témoin invariant dans les cas de pgcd=1 vérifiés, ainsi que causalité du parent. 26 279 origines d'initialisation, toutes les heures des deux lots actives. `PYTHONPATH=. OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python check.py parent.py loader.py` depuis la racine des données gelées, chemins adaptés. Empreinte du pack H1 ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546, parents vérifiés dans le code. Réserve fermée.