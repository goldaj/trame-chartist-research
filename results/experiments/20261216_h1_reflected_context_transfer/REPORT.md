# H+1 — Apprendre des contextes réfléchis ne renforce pas le choix du signe

| Précision directionnelle équilibrée | 2020 | 2021 |
|---|---:|---:|
| CUT | 56,830 % | 53,807 % |
| Contexte strictement identique | 56,291 % | 54,278 % |
| + contextes réfléchis, résidu inversé | 56,109 % | 53,871 % |
| + mêmes contextes, résidu non inversé | 55,924 % | 54,049 % |

Inverser le résidu des contextes réfléchis bat le témoin de +0,185 point en 2020, mais perd −0,178 en 2021, malgré 1 238 puis 1 647 décisions différentes entre les bras. Cela dégrade le score du contexte non augmenté deux fois. En 2021, CUT est dépassé de +0,064 point descriptif [−0,843 ; +1,148] et Brier ne s'améliore pas : 0,248225 vs 0,248220. Le contexte seul fait mieux cette année-là, mais perd en 2020 ; pas de promotion. Ici « pentes » désigne les corps horaires log(C/O), pas les écarts entre deux transactions. Les coûts ou le rendement ne sont pas examinés.

26 279 origines initiales, 8 760 actives par année. Fixture de réflexion et mutation des résidus futurs réussies. `PYTHONPATH=. OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python check.py parent.py loader.py` depuis racine des données gelées avec chemins adaptés. Empreinte du pack H1 ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546, parents vérifiés dans le code. Réserve fermée.