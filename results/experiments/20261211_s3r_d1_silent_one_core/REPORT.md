# D1-1051 — Perte d’un seul noyau, optima immobiles

Précontrôle UTC et deux relectures identiques. **127 clôtures**, 55 fenêtres disjointes au pas maximal ; déplacement seul perdu 76 fois et vitesse seule 51 fois. TRAIN principal : 89 motifs (41 en TRAIN court).

| Bras sur 1 826 jours | Précision équilibrée |
|---|---:|
| TWIN | 54,521 % |
| Perte d’un seul noyau, global | 53,783 % |
| Type de noyau masqué, global | 53,995 % |
| Perte permissive, global | 54,046 % |
| Correction aux seules clôtures | 53,859 % |
| Durée, aux seules clôtures | 54,224 % |

Écart global à TWIN −0,737 point, IC par mois [−2,070 ; +0,470] point. Ni le port quotidien ni le port horaire ne montrent un gain établi. Les résultats mèche avec données 2013–16 ou plus courtes correspondent à l’absence d’ajustement, pas à une égalité obtenue par cette grammaire. Même canon que H1-1151.

Reproduction : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/token_grammar/silent_one_core_d1_1051.py sortie`. Réserve fermée.
