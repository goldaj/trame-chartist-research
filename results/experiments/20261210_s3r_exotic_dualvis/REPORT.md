# H1-1021 · Pivots de visibilité disjoints

La règle ferme quand tous les plus courts trajets de chaque visibilité (haut et bas) passent par leurs propres pivots, et qu'aucun point obligatoire n'est commun. 42 877 origines couvertes et 14 572 fermetures retardées contre le témoin libre. Même s'il coupe fréquemment, ce test compare toutes les origines, sans abstention.

| Bras | Coupes / 43 800 | Précision équilibrée TRAIN long | TRAIN court |
|---|---:|---:|---:|
| CUT | — | 55,714 % | 55,714 % |
| Pivots disjoints | 42 877 | 55,720 % | 55,572 % |
| Pivots présents, libres | 43 698 | 55,702 % | 55,580 % |
| Pivots présents, même masque | 42 877 | 55,683 % | 55,590 % |
| Colinéarités admises | 42 413 | 55,701 % | 55,566 % |
| Durée sur la coupe | 42 877 | 55,703 % | 55,613 % |
| Marginales | 0 | 55,666 % | 55,576 % |

Écart principal : +0,005 point (IC95 % par mois [−0,105 ; +0,104]). 499 décisions diffèrent de CUT mais le Brier se dégrade ; avec le TRAIN court, la grammaire perd 0,142 point par rapport à CUT. Aucune percée, ne pas promouvoir. Rejeu des 6 561 mots synthétiques, deux calculs identiques, réserve fermée, aucun prix ou résultat par observation publié. Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python research/token_grammar/dualvis_h1_1021.py /tmp/trame-h1-1021`.
