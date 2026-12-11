# D1-1046 — Sens du conflit de transport

Précontrôle UTC réussi (jour ordinaire et deux changements d’heure), deux rejeux identiques. Frontières inchangées : **1 216 clôtures**, 501 gauche, 444 mixtes, 271 droite. 885 clôtures dans le TRAIN principal.

| Bras sur 1 826 jours | Précision équilibrée |
|---|---:|
| TWIN | 54,521 % |
| Sens, global | 54,393 % |
| Masqué ou déplacement précédent, global | 54,275 % |
| Sens, apprentissage et correction aux clôtures | 54,215 % |
| Histogramme seul, aux clôtures | 54,393 % |

Sens global vs TWIN : −0,127 point, IC par mois [−1,359 ; +1,022] point. Avantage descriptif de +0,119 point sur le champ masqué global, mais il s’inverse en restreignant l’ajustement à 2015–16 ou en l’étendant jusqu’à 2012. Le Brier est plus bas que TWIN, mais légèrement plus haut que celui du masquage global. Rien ne motive un autre réglage de cette famille, ni un nouveau canon.

Reproduction : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/token_grammar/pulse_transport_side_d1_1046.py sortie`. Réserve fermée.
