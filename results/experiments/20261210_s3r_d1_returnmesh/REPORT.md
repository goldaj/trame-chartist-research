# D1-891 · Le retour redondant donne 52,360 % contre 54,521 % TWIN
Sur 1 826 dates de 2017–21, **1 585** fenêtres certifient un chemin de retour qui subsiste après la disparition de chaque arête. La précision équilibrée est **52,360 %** contre **54,521 %** pour TWIN, écart −2,161 points (IC mensuel [−3,456 ; −0,900]). Témoins TRAIN long : chemin simple 53,530 %, retour direct 52,504 %, pas de frontière 52,478 %, mèche décalée d’une heure 52,673 %. TRAIN récent : 52,249 % pour la règle primaire. L’expérience prévue après le pilote H+1 n’établit donc aucun gain à J+1 non plus.

Précontrôle UTC sur trois dates, fixture causale et 1 441 / 711 dates de TRAIN avec embargo, deux replays privés, réserve fermée. Même grammaire canonique que celle testée à H+1.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/returnmesh_d1_891.py /tmp/returnmesh891`.
