# H1-1157 — Tempo réadmis après confirmation

Deux rejeux identiques, métriques et sorties privées. La fixture retrouve 321 clôtures. Sur BTC, **4 397 clôtures**, 1 684 fenêtres disjointes au pas maximal. Une grille est admise dans 2 832 cas, deux dans 1 565. 4 007 motifs en TRAIN principal.

| Bras sur 43 800 origines | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| Tempo réadmis, global | 55,652 % |
| Nombre de grilles/périodes masqué, même clôture | 55,664 % |
| Frontière permissive, sans garde d’admission | 55,650 % |
| Histogramme, global | 55,668 % |
| Tempo réadmis, aux seules clôtures | 55,703 % |
| Histogramme, aux seules clôtures | 55,717 % |

Écart global à CUT −0,062 point, IC par mois [−0,147 ; +0,021]. Avec le TRAIN court, 55,716 % brut, mais l’écart de quelques millièmes de point ne justifie pas une sélection. Le mode local ne bat ni CUT ni l’histogramme. Nouveau découpage, pas de signal établi.

Reproduction : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/token_grammar/rhythm_confirmation_fork_h1_1157.py sortie`. Réserve fermée.
