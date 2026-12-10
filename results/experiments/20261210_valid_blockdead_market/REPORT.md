# VALID · Différents ordres pour les mêmes mouvements minute

Les 12 rendements M1 ont été retrouvés exactement sur chacune des **43 800** origines H+1 et **1 826** J+1. La frontière « plus aucun ordre ne reste dans le couloir, mais les deux premiers passages restent possibles » ferme **7 557** fenêtres horaires et **329** quotidiennes. L’ambiguïté simple ferme 13 196 et 599, avec des premières positions différentes dans 11 967 et 548 cas. Les M1 observées restent inchangées ; les permutations sont un témoin pour distinguer contenu de bloc et ordre. Deux rejeux identiques et 243 états locaux vérifiés par énumération. Aucun ajustement et aucune cible de marché utilisée par cette analyse.

Rejouer : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/trame_parallel/valid_blockdead_market.py`. Réserve fermée ; prix et cas privés.
