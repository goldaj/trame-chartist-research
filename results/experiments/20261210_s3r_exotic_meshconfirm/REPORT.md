# H1-980 · Répéter les transitions sur deux fragments ne bat pas CUT

Sur **43 800 origines** H+1, 13 580 fenêtres ferment lorsque le trajet réutilise uniquement des transitions déjà observées dans les deux fragments disjoints de neuf heures. Le score est **55,679 %** contre **55,714 %** CUT, écart −0,035 point (IC mensuel [−0,157 ; +0,084]). Les témoins TRAIN long sur le graphe récent seul ou l’union ferment sur 31 845 / 42 621 fenêtres et donnent 55,600 % / 55,638 %. Sans frontière 55,616 % ; mèche retardée 55,626 %. Sur le TRAIN récent, le bras primaire donne 55,623 % ; son témoin retardé monte à 55,718 %, écart brut marginal, sans validation.

Le premier graphe est déjà clos quand on ouvre le second ; aucun mot futur n’est utilisé. La fixture a été rectifiée avant lecture des données pour contenir le trajet récent annoncé. Effet de fréquence indissociable ici (densités des témoins non appariées). Préfixe causal, 35 044 / 17 524 heures TRAIN, deux replays privés, réserve fermée, une grammaire canonique ajoutée.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/meshconfirm_h1_980.py /tmp/meshconfirm980`.
