# H1-977 · EDIT-ALIGN : le petit gain brut ne résiste pas aux blocs
Sur **43 800 origines** H+1, 31 131 fenêtres contiennent un préfixe où l’alignement par insertions/suppressions rapproche corps et variations de volume davantage que les substitutions synchrones seules. Le bras primaire donne **55,731 %** contre **55,714 %** CUT, écart **+0,016 point** (IC mensuel [−0,084 ; +0,117]). TRAIN récent : 55,735 %, analyse secondaire sur la même évaluation. Les témoins TRAIN long donnent 55,683 % (seuil substitutions synchrones), 55,684 % (préfixe sans gain d’alignement), 55,630 % (retard volume), 55,670 % (état final seul). Aucun gain établi.

Le parseur ne recalcule pas une fermeture déjà observée quand on ajoute une heure future (fixture). Même cible et 35 044 / 17 524 heures TRAIN, périodes et empreintes gelées, deux replays privés, réserve fermée. Nouveau mécanisme historique, pas un résultat confirmé.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/editalign_h1_977.py /tmp/editalign977`.
