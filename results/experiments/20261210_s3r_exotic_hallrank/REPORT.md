# H1-1025 · Trois leaders possibles sans consensus

Après avoir observé les trois lettres, une coupe est possible s’il existe une attribution distincte des premiers rangs dans la durée, le nombre d’épisodes et la dernière apparition, sans lettre au premier rang des trois. Les ex æquo restent des ensembles, jamais un départage par nom. Reproduction des 531 441 mots synthétiques ; le bras principal ferme 24 828 fois sur le corpus.

| Bras | Coupes / 43 800 | Précision équilibrée TRAIN long | TRAIN court |
|---|---:|---:|---:|
| CUT | — | 55,714 % | 55,714 % |
| Trois leaders possibles, pas de consensus | 24 828 | 55,683 % | 55,571 % |
| Consensus autorisé | 29 168 | 55,717 % | 55,609 % |
| Consensus autorisé, même masque | 24 828 | 55,704 % | 55,600 % |
| Leaders garantis distincts | 1 887 | 55,706 % | 55,558 % |
| Trois rangs stricts | 740 | 55,712 % | 55,544 % |
| Durée sur la coupe | 24 828 | 55,710 % | 55,540 % |
| Marginales | 0 | 55,710 % | 55,540 % |

Écart principal −0,031 point (IC95 % par mois [−0,142 ; +0,069]). La règle ex æquo rend la couverture exploitable, mais l'absence de consensus ne bat pas le témoin sur le même masque. Aucun gain robuste. Deux rejeux identiques, réserve fermée, aucun prix ou résultat par observation. Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python research/token_grammar/hallrank_h1_1025.py /tmp/trame-h1-1025`.
