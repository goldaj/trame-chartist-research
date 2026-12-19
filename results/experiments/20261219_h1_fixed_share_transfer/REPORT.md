# L’oubli fixe n’améliore pas la direction H+1 non plus
[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 17 520 heures de monitoring 2020/21, banque CUT inchangée. Paramètres du [test J+1](../20261219_meta_fixed_share_d1_pair/REPORT.md) transposés sans rechercher de réglage, temps réels des labels et trou conservé. Réception à une heure après le close modélisée de façon conservative, non mesurée. Contrôle de préfixe réussi.

| Règle | Exactitude équilibrée | Changements d’expert |
|---|---:|---:|
| CUT | 55,31 % | — |
| Expert TRAIN fixe | 55,01 % | 0 |
| Partage 5 % | 54,55 % | 1 335 |
| Sans partage | 54,99 % | 11 |
| Partage, changement possible toutes les 28 origines | 54,08 % | 288 |
| Partage, délai sept heures | 54,20 % | 1 335 |

Le partage modifie 3 026 décisions par rapport à CUT (1 447 réparations, 1 579 dégradations) pour −0,76 point, borne −1,21. Compter les changements d’expert ne revient pas à compter les décisions modifiées. L’oubli réagit plus vite, mais dégrade le résultat sur ce lot. Ce mécanisme testé ne rend pas les réparations d'oracle prédictibles. Aucun score de production, réserve fermée.
`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py CUT.npz` sur la banque gelée. Double rejeu identique : `fe797e2197320ebef3eaeead3eb19f1e1990d4abc61c4e79757ac4efece1c7a2`.