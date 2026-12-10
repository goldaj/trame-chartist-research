# H1-964 · Donner plus de latitude au modèle ne sauve pas la médiante
À représentation et horloge fixes, l'arbre de profondeur 2 donne **55,664 %** contre **55,691 % Ridge** et **55,714 % CUT** sur 43 800 origines. Écart à CUT −0,050 point, IC mensuel [−0,159 ; +0,057]. En retirant les trois champs de frontière, le même arbre ne change **aucune décision**, sur les deux fenêtres d'entraînement ; l'écart maximal entre probabilités vaut 1,2 × 10⁻¹⁵ (arrondi numérique).

L'arbre de profondeur 5 change davantage de décisions (**953** en entraînement long, **1 840** en court), sans gagner sur CUT : 55,686 % dans les deux cas, Brier en retrait. Le meilleur chiffre brut (55,737 %) est celui de l'arbre profond **sans** frontière, et n'établit pas d'amélioration de la grammaire.

Même source, même cible, scikit-learn 1.8.0, un fil CPU, deux rejouages identiques, aucun accès à la réserve ni partage de données par cas. Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/medianttree_h1_964.py /tmp/medianttree964`.
