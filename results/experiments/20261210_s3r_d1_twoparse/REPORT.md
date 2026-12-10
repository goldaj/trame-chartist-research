# J+1 · TWOPARSE : deux fermetures sur 1 826 dates
La double lecture stricte ne ferme qu’à 2 origines (0,11 %) et ne change aucune décision. Sa précision de 54,521 % est celle du repli TWIN, pas un score propre. Le témoin qui réordonne le même bloc ferme 5 fois, sans changer non plus de décision. La grille fixe atteint 54,123 %. Le témoin « au moins un côté » ferme 630 fois et atteint 55,063 % en entraînement long et 55,114 % en court : observation exploratoire, non confirmation de la règle double ni de l’objectif 60 %. Ne pas sélectionner le témoin après observation pour en faire une preuve indépendante.

Corpus H1 Bitstamp épinglé, jours UTC complets. Protocole et code préenregistrés. Deux exécutions identiques ; aucun accès à la réserve. Rejouer avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/twoparse_d1_865.py /tmp/twoparse865`. Le [diagnostic combinatoire](../20261210_gram_twoparse_bound/REPORT.md) explique la rareté.

**Erratum ultérieur :** [le contrôle D1-864…869](../20261210_valid_daily_clock_sweep/REPORT.md) distingue l’agrégation décalée utilisée ici de son alignement UTC corrigé.
