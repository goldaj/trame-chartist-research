# H1-1154 — Appariements opposés selon la distance

Deux rejeux identiques, métriques et sorties privées. La fixture retrouve 9 792 clôtures. Sur BTC, **279 clôtures** dont 249 fenêtres disjointes au pas maximal. Le seul axe actif est le corps dans 161 cas, le volume dans 118 ; les deux diagonales contribuent sur 62 cas. 219 motifs TRAIN principal.

| Bras sur 43 800 origines | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| Appariements opposés, global | 55,655 % |
| Axes et diagonales masqués, global | 55,653 % |
| Durée, global | 55,655 % |
| Accord strict, global | 55,730 % |
| Appariements opposés, aux seules clôtures | 55,710 % |
| Histogramme, aux seules clôtures | 55,710 % |

Écart global à CUT −0,059 point, IC par mois [−0,153 ; +0,025] point. Avec le routeur, égalité arrondie à l’histogramme et aucun gain sur CUT. Les notations géométriques distinguent les formes, mais pas la qualité de prévision. Nouveau découpage, pas de signal établi.

Reproduction : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/token_grammar/norm_matching_h1_1154.py sortie`. Réserve fermée.
