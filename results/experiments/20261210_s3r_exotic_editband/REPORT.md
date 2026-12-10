# H1-978 · Limiter à deux heures conserve le score de l’alignement libre
Sur **43 800 origines** H+1, autoriser un décalage d’au plus deux heures entre mots prix/volume donne **55,729 %** contre **55,731 %** sans limite et **55,714 %** CUT. Écart sur CUT +0,014 point, IC mensuel [−0,086 ; +0,114]. Le témoin à une heure donne 55,682 %, le volume retardé sous bande de deux 55,616 %, et le paquet sans fermeture 55,670 %. Les bras utilisent les mêmes statistiques terminales non contraintes. Le TRAIN récent donne 55,735 % pour la bande de deux, à peu près le chemin libre, mais sur la même évaluation exploratoire.

31 096 fermetures contre 31 131 libres ; le modèle à deux heures reproduit l’ordre de grandeur, donc pas de gain établi ni de motif pour invoquer un décalage supérieur. Contrôle du DP et fixture de préfixe, TRAIN 35 044 / 17 524 heures, deux replays privés, réserve fermée. Même grammaire canonique qu’EDIT-ALIGN.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/editband_h1_978.py /tmp/editband978`.
