# J+1 : l'ordre des chocs reste derrière TWIN

Sur les mêmes 1 826 jours 2017–21 (aucun trou) :

| Variante | BA direction | Brier brut | Corrections / dégradations |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Contraste d'ordre pondéré | 53,191 % | 0,247362 | 201 / 222 |
| Ordre et masse nette | 52,936 % | 0,247352 | 192 / 218 |
| Rotation | 53,063 % | 0,247242 | 191 / 214 |

Primaire : −1,330 point, IC mensuel apparié [−3,685 ; +0,976]. Rotation effective sur 1 783 origines. Le Brier un peu meilleur ne compense pas la baisse de justesse directionnelle et la rotation a le Brier le plus faible. Contrairement à H+1, l'écart de direction du primaire est compatible avec zéro : ne pas généraliser un effet délétère. Aucun signal retenu, aucune réserve ouverte. Fixture à histogramme constant et 25 mutations de la clôture cible passées.

Reproduction : `check.py` et `order_helper.py` dans le même répertoire. Placer [le helper TWIN épinglé](https://github.com/goldaj/trame-chartist-research/blob/main/results/experiments/20261212_valid_twin_reference_replay/check.py) sous le nom `twin_input.py` dans un répertoire du PYTHONPATH avec la racine du bac de recherche ; exécuter `OPENBLAS_NUM_THREADS=1 python /chemin/check.py` depuis celle-ci.
