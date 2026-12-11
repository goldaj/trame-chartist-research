# H1-1153 — Premier point de Pareto non soutenu

Deux rejeux identiques, métriques et sorties privées. La fixture retrouve les 364 clôtures et les trois profondeurs exactes. Sur BTC, **110 clôtures** (89 fenêtres disjointes au pas maximal), dont 56 à profondeur 1/3, 33 à 1/2, 21 à 1 ; 136 motifs en TRAIN principal.

| Bras sur 43 800 origines | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| Pareto non soutenu, global | 55,661 % |
| Profondeur masquée, durée seule ou histogramme global | 55,661 % |
| Pareto non soutenu, aux seules clôtures | 55,733 % |
| Durée, aux seules clôtures | 55,733 % |
| Histogramme, aux seules clôtures | 55,735 % |

Global contre CUT −0,054 point, IC par mois [−0,163 ; +0,050] point. Avec TRAIN court, 55,721 % nominal, identique avec profondeur masquée et durée. Autrement dit, la profondeur encode une différence géométrique bien réelle sans apporter d’avantage établi sur ses témoins.

Reproduction : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/token_grammar/pareto_unsupported_h1_1153.py sortie`. Réserve fermée.
