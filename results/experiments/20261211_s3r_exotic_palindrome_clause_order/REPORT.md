# H1-1147 — Clauses palindromiques

Deux rejeux identiques, métriques et sorties privées. La fixture exhaustive retrouve 17 454 clôtures et les mêmes contre-exemples que GRAM. Sur BTC, **9 120 clôtures**, dont 2 718 origines disjointes au pas maximal ; 4 523 donnent l’avantage à l’ordre chronologique, 4 597 au regroupement pair/impair. 7 783 clôtures sur TRAIN 2013–16.

| Bras sur 43 800 origines | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| Clauses, global | 55,713 % |
| Coûts et nombre de clauses masqués, global | 55,706 % |
| Durée, global | 55,715 % |
| Histogramme, global | 55,743 % |
| Clauses, aux seules clôtures | 55,720 % |
| Histogramme, aux seules clôtures | 55,717 % |

Le candidat principal reste à −0,001 point de CUT, IC par mois [−0,081 ; +0,078]. Son écart avec le masquage est +0,007 point [−0,007 ; +0,021]. L’histogramme global ne doit pas être promu sur son classement dans ce lot exploratoire. La règle de frontière est nouvelle au registre, pas le niveau de prévision. Rien n’atteint 60 %.

Reproduction : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/token_grammar/palindrome_clause_order_h1_1147.py sortie`. Réserve fermée.
