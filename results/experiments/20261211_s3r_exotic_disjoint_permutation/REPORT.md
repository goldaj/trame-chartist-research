# H1-1148 — Transpositions disjointes

Deux rejeux identiques, métriques et sorties privées. La fixture retrouve les 1 740 clôtures. Sur BTC, **4 256 clôtures**, 2 150 fenêtres disjointes, 3 526 clôtures TRAIN 2013–16. Deux types de paire chronologique comptent seulement quatre clôtures chacun ; les quatre autres types en comptent de 506 à 1 439.

| Bras sur 43 800 origines | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| Transpositions disjointes, global | 55,717 % |
| Durée, global | 55,713 % |
| Éligibilité sans disjonction, global | 55,673 % |
| Transpositions disjointes, aux clôtures | 55,718 % |
| Durée, aux clôtures | 55,728 % |

Écart global contre CUT +0,003 point, IC par mois [−0,075 ; +0,081]. Le routeur durée suffit à battre le routeur qui lit le support ; ne pas choisir un réglage sur le meilleur chiffre brut. Nouveau découpage, pas de nouveau niveau prédictif.

Reproduction : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/token_grammar/disjoint_permutation_h1_1148.py sortie`. Réserve fermée.
