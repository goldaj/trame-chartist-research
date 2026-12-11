# H1-1156 — Opposition entre le meilleur chemin et la somme des chemins

Deux rejeux identiques, métriques et sorties privées. La fixture retrouve 10 038 clôtures. Sur BTC, **25 606 clôtures** (4 321 fenêtres disjointes au pas maximal), dont 11 967 dans un sens et 13 639 dans l’autre ; 19 804 cas TRAIN principal.

| Bras sur 43 800 origines | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| Les deux lectures, global | 55,663 % |
| Somme des chemins seule, même clôture | 55,663 % |
| Meilleur chemin seul, même clôture | 55,661 % |
| Histogramme et dernière lettre, global | 55,736 % |
| Les deux lectures, aux clôtures | 55,729 % |
| Somme seule, aux clôtures | 55,729 % |
| Histogramme, aux clôtures | 55,738 % |

Écart global à CUT −0,051 point, IC par mois [−0,133 ; +0,034]. Couverture élevée, mais le second lecteur n’ajoute pas de précision équilibrée mesurée au premier ; le routeur histogramme reste devant le filtre à deux lectures. Nouveau découpage, pas de signal établi.

Reproduction : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/token_grammar/path_mass_split_h1_1156.py sortie`. Réserve fermée.
