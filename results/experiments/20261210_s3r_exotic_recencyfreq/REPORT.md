# H1-1020 · Mémoire contre rareté

On attend que les trois lettres aient été vues. Ensuite, avant chaque nouvelle lettre, les deux classements sont établis : celle vue il y a le plus longtemps, et la seule moins fréquente si elle existe. Le token ferme quand la première revient alors qu’elles sont différentes. Les 59 049 mots ternaires passent un parseur indépendant, les six permutations et le test de tous les préfixes.

| Règle | Coupes / 43 800 | Précision équilibrée TRAIN long | TRAIN court |
|---|---:|---:|---:|
| CUT | — | 55,714 % | 55,714 % |
| Retour de la plus ancienne, rareté en désaccord | 12 218 | 55,679 % | 55,588 % |
| Retour de la plus ancienne, libre | 26 961 | 55,689 % | 55,590 % |
| Retour de la plus ancienne, même masque | 12 218 | 55,668 % | 55,581 % |
| Retour de la plus rare, ancienneté en désaccord | 8 846 | 55,736 % | 55,531 % |
| Durée sur la coupe | 12 218 | 55,693 % | 55,589 % |
| Marginales | 0 | 55,686 % | 55,573 % |

Écart principal −0,035 point (IC95 % par mois [−0,125 ; +0,056]). Le candidat ne dépasse pas le témoin durée, malgré une couverture large. Le témoin de rareté dépasse légèrement CUT en entraînement long, mais perd avec le court et son Brier long se dégrade : aucun signal robuste. Même protocole et réserve fermée, deux rejeux identiques, aucun prix ou résultat par observation publié. Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python research/token_grammar/recencyfreq_h1_1020.py /tmp/trame-h1-1020`.
