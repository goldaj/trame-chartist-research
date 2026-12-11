# D1-1052 — Minimum de phrases avec dictionnaires croisés

Précontrôle UTC et deux relectures identiques. **705 clôtures**, dont 154 fenêtres disjointes au pas maximal. Deux sens presque équilibrés (358 / 347) et 557 clôtures en TRAIN principal.

| Bras sur 1 826 jours | Précision équilibrée |
|---|---:|
| TWIN | 54,521 % |
| Dictionnaires croisés, global | 53,724 % |
| Écart des coûts masqué, global | 53,724 % |
| Durée, global | 53,724 % |
| Histogrammes de demi-fenêtres, global | 53,783 % |
| Dictionnaires croisés, correction aux clôtures | 53,572 % |
| Histogramme, correction aux clôtures | 53,597 % |

Écart global à TWIN −0,796 point, IC par mois [−2,260 ; +0,746]. Le TRAIN 2015–16 (53,444 %) ou prolongé jusqu’en 2012 (53,368 %) ne modifie pas le verdict. La compression croisée n’améliore pas la prévision malgré sa fréquence ; l’égalité de score avec masquage n’implique pas que toutes les décisions soient identiques. Même canon que H1-1152.

Reproduction : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/token_grammar/cross_dictionary_clauses_d1_1052.py sortie`. Réserve fermée.
