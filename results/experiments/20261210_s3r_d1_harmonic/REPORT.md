# D1-887 · HARMONIC-ROOTS à J+1 : 53,325 % contre TWIN 54,521 %
Sur **1 826 dates** communes 2017–21, la triple annulation ferme 338 fenêtres de 24 corps exactement alignés UTC. Écart −1,195 point (IC mensuel [−2,489 ; +0,124]). Quand les neutres observés ne font pas avancer l’horloge, on retrouve 338 fermetures (pas nécessairement aux mêmes positions), avec un score de 53,300 %. Sur le TRAIN long de 1 441 jours, les témoins donnent 53,326 % (bilan simple), 53,385 % (moment), 52,783 % (alternance), 53,342 % (état final seul) et 53,724 % (bilan avec densité appariée sur TRAIN). Cette dernière ablation ferme seulement 257 jours en MONITOR, contre 338 pour la règle primaire : l’appariement TRAIN ne garantit pas la même densité sur le lot suivant. Sur le TRAIN récent de 711 jours, la règle primaire donne 51,706 %.

Précontrôle UTC sur trois dates et deux replays privés, réserve fermée. Aucun bras au-dessus de TWIN, pas de nouveau mécanisme canonique, ni de retouche du témoin pour équilibrer les fréquences MONITOR.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/harmonic_d1_887.py /tmp/harmonic887`.
