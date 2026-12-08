# D1-363 · DIRHINGE : moins de mauvaises bascules, mais pas de gain sur TWIN

En transposant la perte de marge de [H1-446](../20261207_s3r_exotic_dirhinge/REPORT.md), la grammaire dynamique inter-places change 19 décisions contre 144 avec Ridge : 9 réparées et 10 dégradées, au lieu de 65 et 79. Les deux Ridge de D1-362 sont reproduits exactement. Cela ne démontre ni une meilleure information de la grammaire, ni la supériorité du décodeur.

| Bras sur 1 826 jours | Direction J+1 équilibrée | Brier (descriptif) |
|---|---:|---:|
| TWIN | 54,521 % | 0,247736 |
| Marge directionnelle, clauses réelles | 54,436 % | 0,247729 |
| Marge directionnelle, clauses permutées | 54,266 % | 0,247733 |
| Marge directionnelle, marges simples | 54,275 % | 0,247726 |
| Ridge, clauses réelles | 53,369 % | 0,247837 |
| Ridge, marges simples | 54,826 % | 0,247706 |

La marge réelle perd −0,085 point contre TWIN (IC apparié mensuel [−0,598 ; +0,448]). Son +1,067 point sur le même encodage en Ridge est compatible avec zéro (IC [−0,230 ; +2,411]) et ne bat pas le Ridge parcimonieux. Sur 1 562 jours éligibles, 1 430 étaient ajustables ; les autres restent TWIN. Aucun poids ni seuil à retoucher sur ce lot.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/dirhinge_d1.py), [agrégats](metrics.json). Deux répliques identiques ; contrôles causaux repris. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/dirhinge_d1.py daily363/a`. Archives et repères épinglés par empreinte, aucune sortie individuelle publiée, réserve fermée.
