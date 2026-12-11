# H1-1150 — Première divergence entre deux pertes de reconstruction

Deux rejeux identiques, métriques et sorties privées. La fixture retrouve les 13 264 clôtures. Sur BTC, **6 547 clôtures**, 2 304 fenêtres disjointes et 5 983 motifs TRAIN 2013–16. Deux sens du désaccord : 3 466 et 3 081.

| Bras sur 43 800 origines | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| Désaccord signé, global | 55,728 % |
| Désaccord masqué, mêmes durée et coûts | 55,728 % |
| Durée, global | 55,733 % |
| Histogramme, global | 55,743 % |
| Premier accord améliorant les pertes, global | 55,720 % |
| Désaccord signé, aux seules clôtures | 55,728 % |
| Durée, aux seules clôtures | 55,730 % |

Écart global à CUT +0,014 point, IC par mois [−0,058 ; +0,083] point. Face au masquage, +0,00013 point brut, ce qui ne permet pas d’attribuer un gain au sens du désaccord. Le décalage donne aussi une valeur nominale plus haute que le candidat. Nouveau découpage, pas de signal établi.

Reproduction : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/token_grammar/norm_split_conflict_h1_1150.py sortie`. Réserve fermée.
