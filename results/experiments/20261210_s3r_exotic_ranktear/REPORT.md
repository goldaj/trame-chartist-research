# H1-950 · RANKTEAR
Le premier préfixe de huit bougies closes qui contient une permutation 2413 ou 3142 entre les rangs du corps absolu et du volume déclenche une correction. Le [contrôle combinatoire préalable](../20261210_gram_ranktear/REPORT.md) distingue cette règle d’un nombre d’inversions. Un quartet à égalité ne certifie rien ; si plusieurs quartets apparaissent en même temps, le premier dans l’ordre des indices fixe la classe.

| Variante | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| RANKTEAR, entraînement long | 55,728 % |
| RANKTEAR, entraînement court | 55,702 % |
| Mêmes frontières sans classe, long | 55,664 % |
| Coupure fixe, long | 55,703 % |
| Association contemporaine, support commun | 55,651 % |
| Volume décalé, même support commun | 55,677 % |

Sur 43 800 origines, 30 955 ont une fermeture, et 24 613 ferment sous les deux appariements. 224 décisions diffèrent de CUT. Gain primaire +0,013 point, IC par mois [−0,043 ; +0,072] point. Brier 0,24564248 contre 0,24564200 (plus bas = meilleur). Pas d’amélioration établie, malgré la couverture. Le rang de volume est sans unité et ne remplace ni une validation inter-places ni une variante en or. Réserve 2022–26 fermée.

Rejouer depuis un environnement TRAME avec la source H1 épinglée : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/ranktear_h1_950.py /tmp/ranktear950`. Deux répétitions identiques octet pour octet ; seules les métriques agrégées sont publiées.
