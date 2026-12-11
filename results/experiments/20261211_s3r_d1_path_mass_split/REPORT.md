# D1-1056 — Opposition entre le meilleur chemin et la somme des chemins

Précontrôle UTC et deux relectures identiques. **948 clôtures**, dont 171 fenêtres disjointes au pas maximal ; 416 et 532 selon le sens de l’opposition. 767 cas en TRAIN principal.

| Bras sur 1 826 jours | Précision équilibrée |
|---|---:|
| TWIN | 54,521 % |
| Les deux lectures, global | 52,970 % |
| Somme des chemins seule, même clôture | 52,911 % |
| Meilleur chemin seul, même clôture | 52,920 % |
| Durée, global | 53,826 % |
| Les deux lectures, aux clôtures | 53,098 % |
| Histogramme, aux clôtures | 53,961 % |

Global contre TWIN −1,550 point, IC par mois [−3,120 ; +0,044]. Un TRAIN étendu à 2012 remonte à 54,284 %, mais la somme seule et le meilleur chemin seul font exactement le même score dans cette fenêtre. L’opposition de lectures est fréquente sans améliorer la décision. Même canon que H1-1156.

Reproduction : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/token_grammar/path_mass_split_d1_1056.py sortie`. Réserve fermée.
