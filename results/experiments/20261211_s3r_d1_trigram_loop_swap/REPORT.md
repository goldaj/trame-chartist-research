# D1-1049 — Excursions à trigrammes conservés

Précontrôle UTC et deux rejeux identiques. **Zéro clôture sur les corps** sur les 1 826 origines MONITOR, et zéro sur chaque TRAIN (y compris depuis 2012). Même la règle d’éligibilité, avant d’exiger l’inversion de polarité, ne se déclenche pas sur les corps. La variante mèche fournit 10 motifs en TRAIN principal et 11 avec 2012, sous le seuil de 40.

Aucune correction de TWIN avec cette frontière. L’histogramme seul s’ajuste et donne 54,385 % (TRAIN principal) contre 54,521 %, mais ce n’est pas un score de la grammaire. Le test met en évidence un problème de fréquence du motif et non la qualité du décodeur ; ne pas élargir les seuils en regardant le score de ce même lot. Même canon que H1-1149.

Reproduction : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/token_grammar/trigram_loop_swap_d1_1049.py sortie`. Réserve fermée.
