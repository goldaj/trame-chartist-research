# H1-1152 — Minimum de phrases avec dictionnaires croisés

Deux rejeux identiques, métriques et sorties privées. La fixture retrouve les 16 524 clôtures. Sur BTC, **16 475 clôtures**, dont 3 495 fenêtres disjointes au pas maximal ; 12 441 cas en TRAIN principal et deux sens représentés (8 542 / 7 933).

| Bras sur 43 800 origines | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| Dictionnaires croisés, global | 55,722 % |
| Écart des coûts masqué, global | 55,715 % |
| Histogrammes de demi-fenêtres, global | 55,754 % |
| Premier facteur commun, global | 55,743 % |
| Dictionnaires croisés, aux clôtures | 55,726 % |
| Histogramme, aux clôtures | 55,724 % |

Écart global à CUT +0,008 point, IC par mois [−0,080 ; +0,096] point. Ni le léger écart à l’histogramme avec correction locale ni le petit avantage contre masquage ne justifient un gain établi. Les références simples montrent qu’abondance de motifs ne signifie pas qualité de prévision.

Reproduction : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/token_grammar/cross_dictionary_clauses_h1_1152.py sortie`. Réserve fermée.
