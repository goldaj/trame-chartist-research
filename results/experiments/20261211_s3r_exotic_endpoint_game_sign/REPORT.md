# H1-1276 · Jeu des extrémités

**55,692 %** contre **55,714 %** CUT, écart −0,023 point (IC95 % par mois [−0,113 ; +0,075]). Parité simple 55,735 % (exploratoire), durée seule 55,701 %, histogramme 55,720 %, simple regret 55,692 %, zéro accepté 55,666 %. Sur le masque du jeu, durée seule **55,723 %**, candidat 55,713 %. La résolution alternée ne démontre aucun gain.

4 077 fermetures sur 43 800 origines (9,31 %), 2 074 / 1 234 / 769 à 4/6/8 lettres ; TRAIN long 3 150. Le témoin sans jeu, parité, ferme 14 968 fois. TRAIN court du candidat 55,617 %, étendu 55,348 %. Ne pas sélectionner la parité sur ce lot ni modifier le repère.

Fixture Python exhaustive et contrôle des suffixes passés, deux sorties identiques : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python research/token_grammar/endpoint_game_sign_h1_1276.py sortie`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/endpoint_game_sign_h1_1276.py). Pas d’accès à la réserve.
