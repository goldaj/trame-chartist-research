# H1-984 · SYNDROME-FIXED

À coefficients identiques, changer les positions 2/3 du volume donne **55,625 %** contre **55,607 %** pour le naturel et **55,714 % CUT**. Permuté moins naturel : +0,018 point, IC mensuel apparié [−0,031 ; +0,067] point. Avec TRAIN long, durée seule = 55,617 %, contenu seul = 55,619 %, token retiré = 55,601 %. Ces écarts ne départagent pas les choix. À la différence du test à coefficients séparés, les sorties des deux lectures sont à présent strictement identiques dans les 7 206 fenêtres où aucune ne ferme (vérifié aussi avec le TRAIN court).

Mêmes 43 800 origines, deux rejeux identiques, réserve fermée. Rejouer : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/syndromefixed_h1_984.py /tmp/trame-h984`. Les cas restent locaux. Pas de nouvelle entrée au registre : ce sont des ablations.
