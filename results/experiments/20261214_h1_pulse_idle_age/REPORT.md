# H+1 · Comprimer les petits mouvements ouvre plus de fronts, sans avantage répliqué

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Les petits mouvements observés sont codés zéro selon le quartile TRAIN. L’horloge active émet 6 067/6 049 fois (2020/21), contre 5 394/5 814 sous limite physique : +673/+235 émissions et 258/119 fronts avancés parmi les émissions communes. À front identique aucun signe final ne diffère, comme prévu.

| Précision équilibrée, grille entière | 2020 | 2021 |
|---|---:|---:|
| CUT local | 56,819 % | 53,813 % |
| Dernier signe, limite physique | 56,960 % | 53,814 % |
| Dernier signe, activité | 56,961 % | 53,790 % |

2020 : respectivement 23/11 et 33/21 réparations/dommages, bornes +0,047 et +0,001 point. En 2021 : 15/15 et 25/27, bornes −0,156 et −0,250. Le dénominateur ne bouge pas, et les baisses de certains témoins (par ex. durée physique : 58/85 en 2021) ne sont pas un gain du candidat. L’élargissement du vocabulaire des rythmes n'apporte donc pas de gain transférable. Garde UTC et préfixes vérifiés. `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_M1 CUT_NPZ`. Aucun prix, cas individuel ni réserve.
