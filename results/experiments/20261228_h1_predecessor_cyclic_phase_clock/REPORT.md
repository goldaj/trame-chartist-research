# Phase cyclique libre du mot précédent à H+1

Préenregistrement `c1a7225846533ded8cb2b917e89a9b3ea5503014`. 26 244 fixtures, 209 952 vérifications de préfixe et 1 838 durées exactement retardées, 16 SHA-256 natifs vérifiés. 8749 TRAIN 2018, deux fenêtres 1453 DEV. 18 évaluations. PHASE0 reproduit les scores REPEAT antérieurs.

| Bras | Août–sept. BA % | Nov.–déc. BA % | Correctes nettes vs LAST | Borne delta BA pp |
|---|---:|---:|---:|---:|
| LAST | 54.907 | 57.060 | 0 / 0 | 0.000 / 0.000 |
| AGE | 54.907 | 57.060 | 0 / 0 | 0.000 / 0.000 |
| LENGTH | 54.907 | 57.060 | 0 / 0 | 0.000 / 0.000 |
| EMIT | 54.739 | 56.763 | -2 / -4 | -0.535 / -0.876 |
| CYCLIC | 54.898 | 57.060 | 0 / 0 | -0.153 / 0.000 |
| PHASE0 | 54.313 | 57.528 | -8 / 7 | -1.079 / 0.033 |
| FIX4 | 54.907 | 57.060 | 0 / 0 | 0.000 / 0.000 |
| CLOCK-LAG | 54.823 | 56.569 | -1 / -7 | -0.226 / -1.155 |
| TOKEN-LAG | 55.049 | 57.060 | 2 / 0 | 0.000 / 0.000 |

CYCLIC ferme 230/230 tokens, dont 188/183 déclenchés, vs PHASE0 359/378 (348/364). CYCLIC et CLOCK-LAG ont des états différents sur 615/675 heures, CLOCK-LAG et TOKEN-LAG 507/558. CYCLIC et LAST ont exactement autant de réponses correctes dans les deux fenêtres, BA 54,898/57,060 vs LAST 54,907/57,060. En première fenêtre CYCLIC répare 2 et dégrade 2, seconde aucune modification (voir agrégats). AGE/LENGTH/FIX4 répliquent LAST, EMIT fait moins bien. La phase libre retire le petit gain PHASE0 de la seconde fenêtre. Pas de transfert du résultat J+1 ni de bénéfice prédictif confirmable, aucun nouveau réglage. Dans JSON ANY_MAX et vsMAX désignent PHASE0. CUT non apparié, réserve fermée, données Bitstamp déjà disponibles pour recherche non commerciale. Reproduction `python run.py Q1Q2_DIR Q3_DIR Q4_DIR DEV_DIR`; hashes dans code, agrégats sans prix, poids ou résultat par origine.