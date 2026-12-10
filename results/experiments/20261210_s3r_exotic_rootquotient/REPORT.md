# H1-976 · Quatre champs de quotient n’améliorent pas la précision
Sur **43 800 origines** H+1 et à frontières strictement identiques (7 604 fermetures), le quotient HARMONIC-ROOTS donne **55,685740 %**, contre **55,685613 %** sans les quatre champs et **55,714272 %** CUT. Écart sur CUT −0,0285 point (IC mensuel [−0,122 ; +0,055]). Quatre champs descriptifs de la marche cumulative donnent 55,687961 % et le quotient d’hier 55,678694 %. Sur le TRAIN récent aucun des bras ne dépasse le repère.

Le quotient raffine des collisions synthétiques, mais aucune amélioration directionnelle n’apparaît ici. Le masque commun au témoin retardé couvre l’ensemble des origines, TRAIN 35 044 / 17 524 heures, reconstruction exacte contrôlée par préfixe et deux replays privés. Aucune lecture de réserve, ni nouvel identifiant car la frontière ne change pas.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/rootquotient_h1_976.py /tmp/rootquotient976`.
