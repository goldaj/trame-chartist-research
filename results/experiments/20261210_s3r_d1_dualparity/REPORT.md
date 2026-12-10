# D1-893 · La double parité ordonnée ne bat pas TWIN à J+1
Sur **1 826 dates** communes 2017–21, la double condition de parité ferme 1 160 fenêtres. Précision équilibrée **52,758 %** contre **54,521 %** pour TWIN, écart −1,763 point (IC mensuel [−3,214 ; −0,274]). Les témoins TRAIN long donnent 53,775 % pour la co-occurrence impaire, 53,580 % pour marges paires seulement, 52,715 % sans la frontière et 52,758 % en retardant le volume. Une précision identique n’implique pas les mêmes décisions. Avec le TRAIN récent, le bras principal donne 51,741 %.

Fixture d’ordre à histogramme identique et identité des parités sur tous les préfixes, 1 441 / 711 dates TRAIN avec embargo, précontrôle UTC et deux replays privés, réserve fermée. Même grammaire canonique qu’à H+1.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/dualparity_d1_893.py /tmp/dualparity893`.
