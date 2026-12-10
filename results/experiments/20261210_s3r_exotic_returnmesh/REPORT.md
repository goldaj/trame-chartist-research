# H1-979 · Le retour redondant donne 55,580 % contre 55,714 % CUT
Sur **43 800 origines** H+1, 29 160 fenêtres ferment lorsque le retour vers le premier symbole survit à la suppression de toute arête individuelle du chemin de transitions observées. La précision équilibrée est **55,580 %**, écart −0,134 point contre CUT (IC mensuel [−0,257 ; −0,019]). Les témoins TRAIN long donnent 55,620 % (tout chemin), 55,560 % (retour direct), 55,596 % (état final seul) et 55,552 % (mèche retardée d’une heure). Le bras primaire entraîné sur le TRAIN plus récent donne 55,673 %. Aucun bras ne dépasse le repère.

La fréquence empirique descriptive (66,6 %) est proche du calcul synthétique à 18 symboles (66,2 %), sans prouver que les transitions réelles sont indépendantes ni que le code prédit mieux. Fixture causale, source H1 épinglée, 35 044 / 17 524 heures TRAIN, deux replays privés, réserve fermée, une grammaire canonique ajoutée.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/returnmesh_h1_979.py /tmp/returnmesh979`.
