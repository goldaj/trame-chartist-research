# H1-991 · LATENCE-MOMENT

La règle ferme **18 528** fenêtres sur 43 800 et atteint **55,629 %** (TRAIN long), contre **55,714 % CUT**, écart −0,085 point. Le témoin sans robustesse ferme 30 530 et donne 55,638 %. Avec le TRAIN récent, le principal atteint 55,741 %, mais l’écart +0,026 point a un IC apparié direct [−0,070 ; +0,119] point : pas de gain établi. Exiger que le cumul conserve aussi son signe ramène les fermetures à 11 632, sans battre CUT. Les mêmes contrôles et les deux rejeux reproduisent le test technique, pas un résultat indépendant hors MONITOR.

Rejouer : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/neutralmoment_h1_991.py /tmp/trame-h991`. Réserve fermée ; aucun prix ou cas publié.
