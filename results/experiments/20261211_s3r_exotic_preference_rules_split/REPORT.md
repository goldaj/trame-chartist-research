# H1-1158 — Deux règles de préférence cessent de partager une tête

Deux relectures identiques, métriques et sorties privées. La fixture retrouve 2 280 clôtures. Sur BTC, **200 clôtures**, dont 178 fenêtres disjointes au pas maximal ; 108 motifs TRAIN principal. Dans 116 cas, le total des rangs privilégie la fenêtre à deux bougies et les accords par paires celle d’une bougie.

| Bras sur 43 800 origines | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| Les deux règles, global | 55,686 % |
| Une seule tête conservée (l’une ou l’autre), global | 55,686 % |
| Durée ou histogramme, global | 55,686 % |
| Correction aux seules clôtures | 55,710 % |

Écart global à CUT −0,028 point, IC par mois [−0,105 ; +0,043]. En correction locale, durée et histogramme font également 55,710 % arrondi. Nouveau découpage, pas de signal établi.

Reproduction : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/token_grammar/preference_rules_split_h1_1158.py sortie`. Réserve fermée.
