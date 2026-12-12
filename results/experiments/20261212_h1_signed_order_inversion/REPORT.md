# H+1 : l'ordre relatif des chocs intenses n'améliore pas CUT

| Bloc | 2017–21 (43 800 h) | 2018–21 actif (35 040 h) | Corrections / dégradations |
|---|---:|---:|---:|
| CUT | 55,714 % | 56,282 % | 0/0 |
| Ordre pondéré moins brut | 55,575 % | 56,108 % | 159/220 |
| Ordre brut et masse nette | 55,642 % | 56,191 % | 110/142 |
| Rotation de quatre positions | 55,670 % | 56,226 % | 145/165 |
| Retard 24 h | 55,657 % | 56,211 % | 123/148 |

Primaire, delta −0,140 point sur le support complet (IC apparié mensuel 95 % [−0,228 ; −0,048]) et −0,174 sur support actif [−0,292 ; −0,066]. Brier brut complet 0,245621 vs 0,245642 ; cette faible amélioration de probabilité brute ne se transforme pas en décisions correctes. Aucun candidat directionnel retenu. La rotation change numériquement le contraste sur 34 636 origines actives ; son score plus élevé suggère que le contraste exact n'est pas nécessaire ici, pas que la rotation soit validée. Deux chemins à histogramme identique séparent le contraste (0 vs 1/6) et 25 mutations au-delà de l'origine n'ont aucun effet.

2017 : historique de données disponible mais aucun résidu CUT antérieur dans l'archive, donc repli CUT pour les 8 760 heures, sans interpréter ce lot comme une validation du candidat. Voir le prévol pour le premier calcul refusé. Ne rien réoptimiser sur MONITOR. Aucune réserve 2022–26 lue. Rejouer depuis la racine du bac de recherche avec `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python /chemin/check.py`, entrées épinglées SHA-256 dans le code.
