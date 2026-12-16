# H+1 — Le voisinage des tokens réduit l’erreur probabiliste, pas celle du signe

| Précision directionnelle équilibrée | 2020 | 2021 |
|---|---:|---:|
| CUT | 56,830 % | 53,807 % |
| Contexte strict | 56,291 % | 54,278 % |
| Décodeur à voisins ordinaux | 56,418 % | 53,822 % |
| Voisins à étiquettes permutées | 56,571 % | 53,679 % |

Le Brier est plus faible que le contexte strict dans les deux lots (0,244703 vs 0,245578 et 0,247930 vs 0,248027), mais la grille témoin réduit aussi le Brier. L’ordre ordinal n’apporte pas de gain directionnel répété : derrière le témoin en 2020, devant en 2021 où le gain face à CUT n’est que +0,015 [−0,878 ; +0,981] point. Relabeller le voisinage change 428 et 707 prévisions de signe. 277 réparations/311 dégradations puis 693/693 pour le noyau ordinal. Lissage utile au mieux pour la calibration ; pas de promotion directionnelle.

26 279 origines initiales, 8 760 actives par année. Fixture de voisinage et mutation future réussies ; contexte strict reproduit. `PYTHONPATH=. OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python check.py parent.py loader.py` depuis racine des données gelées avec chemins adaptés. Empreinte du pack H1 ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546, parents vérifiés dans le code. Réserve fermée.