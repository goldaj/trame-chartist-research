# D1-1047 — Clauses palindromiques

Précontrôle UTC et deux rejeux identiques. **351 clôtures** (107 fenêtres disjointes au pas maximal), avec 166 gains de l’ordre chronologique contre 185 de l’ordre pair/impair ; 284 clôtures sur TRAIN 2013–16.

| Bras sur 1 826 jours | Précision équilibrée |
|---|---:|
| TWIN | 54,521 % |
| Clauses, global | 53,826 % |
| Coûts et nombre de clauses masqués, global | 53,834 % |
| Histogramme, global | 53,750 % |
| Clauses, aux seules clôtures | 54,309 % |
| Histogramme, aux seules clôtures | 54,156 % |

Global : −0,695 point contre TWIN, IC par mois [−1,802 ; +0,405]. Le TRAIN 2015–16 réduit l’écart (54,470 %), mais ni ce résultat ni le routeur ne dépassent TWIN. Même canon que H1-1147, aucun succès à 60 %.

Reproduction : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/token_grammar/palindrome_clause_order_d1_1047.py sortie`. Réserve fermée.
