# D1-892 · Les transitions des deux demi-journées ne battent pas TWIN
Sur 1 826 dates communes, **996** ferment par le chemin d’arêtes vues dans les deux moitiés. Précision équilibrée **53,411 %** contre **54,521 %** pour TWIN, écart −1,110 point (IC mensuel [−2,614 ; +0,392]). Témoins TRAIN long : graphe récent 53,114 %, union 53,148 %, sans frontière 53,038 %, mèche retardée 53,495 %. TRAIN récent : 52,054 % au bras primaire. Les densités de fermeture diffèrent (1 629 pour le graphe récent et 1 814 pour l’union), donc l’écart descriptif aux témoins ne prouve pas l’utilité de la réplication des transitions.

Précontrôle UTC sur trois dates et fixture causale en deux fragments, 1 441 / 711 jours de TRAIN avec embargo, deux replays privés, réserve fermée. Même grammaire qu’à H+1.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/meshconfirm_d1_892.py /tmp/meshconfirm892`.
