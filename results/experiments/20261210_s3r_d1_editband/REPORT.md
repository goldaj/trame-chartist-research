# D1-890 · Une bande de deux heures ne redresse pas EDIT-ALIGN à J+1
Sur **1 826 dates** appariées, limiter le chemin prix-volume à ±2 heures produit **53,317 %** contre **53,266 %** sans limite et **54,521 %** pour TWIN, écart −1,204 point (IC mensuel [−2,370 ; −0,034]). On passe de 1 725 à 1 717 fermetures. Témoins : ±1 heure 53,207 %, volume retardé 52,919 %, paquet terminal sans frontière 53,664 %. Même paquet final pour toutes les variantes. Avec le TRAIN récent, le bras primaire donne 51,698 %.

Le comportement côte à côte avec H1-978 indique que borner l’écart conserve le niveau du modèle libre, sans signal robuste à H+1 ni avantage à J+1. 1 441 et 711 jours de TRAIN avec embargo, précontrôle UTC et fixture DP, sorties privées rejouées à l’identique, réserve fermée. Même grammaire canonique.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/editband_d1_890.py /tmp/editband890`.
