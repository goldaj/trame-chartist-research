# D1-889 · EDIT-ALIGN ne se transfère pas en avantage quotidien
Le premier gain d’alignement des mots de prix et volume ferme **1 725** des **1 826 dates** à J+1. Précision équilibrée **53,266 %** contre **54,521 %** pour TWIN, écart −1,255 point (IC mensuel [−2,345 ; −0,179]). Les témoins TRAIN long donnent 53,334 % (substitution synchrone), 53,224 % (pas de gain d’alignement), 53,232 % (volume retardé) et 53,664 % (état final sans frontière). Sur le TRAIN récent, le bras principal donne 51,690 %. Le petit écart brut positif à H+1 n’est pas reproduit à J+1 sur cette grammaire.

1 441 et 711 jours de TRAIN avec embargo, précontrôle UTC sur trois dates et fixture de préfixe, deux replays privés, réserve fermée. Même mécanisme canonique, pas de nouveau décompte de grammaire.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/editalign_d1_889.py /tmp/editalign889`.
