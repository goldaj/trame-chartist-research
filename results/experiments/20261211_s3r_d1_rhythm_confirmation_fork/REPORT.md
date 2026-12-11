# D1-1057 — Tempo réadmis après confirmation

Précontrôle UTC et deux relectures identiques. **167 clôtures** dont 62 fenêtres disjointes au pas maximal. Une grille admise dans 114 cas et deux dans 53 ; 115 motifs en TRAIN principal.

| Bras sur 1 826 jours | Précision équilibrée |
|---|---:|
| TWIN | 54,521 % |
| Tempo réadmis, global | 53,902 % |
| Nombre de grilles/périodes masqué, même clôture | 53,902 % |
| Frontière permissive, sans garde d’admission | 53,969 % |
| Tempo réadmis, aux seules clôtures | 54,427 % |
| Durée, aux seules clôtures | 54,427 % |
| Histogramme, aux seules clôtures | 54,537 % |

Écart global à TWIN −0,619 point, IC par mois [−1,645 ; +0,419]. Sans signal rythmique détaillé, l’histogramme local donne à peine +0,017 point brut contre TWIN. Il ne valide pas la nouvelle règle. Même canon que H1-1157.

Reproduction : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/token_grammar/rhythm_confirmation_fork_d1_1057.py sortie`. Réserve fermée.
