# VALID · Vérifier que l’effet d’horloge ne tient pas à une seule année
Le rejeu quotidien aligné de LATTICEGATE perd **2,449 points** par rapport au même modèle avec l'ancienne convention. Il répare 70 décisions, mais en dégrade 114. La baisse de précision équilibrée se retrouve dans chacune des cinq années (de −0,215 à −4,989 points), sur étiquettes, dates et repère exactement identiques. Les erreurs ajoutées comprennent 58 faux positifs et 56 faux négatifs. Ce n'est pas le déplacement d'une seule période ou d’une seule classe.

À H+1, réaligner les clôtures minute/heure change 724 décisions, mais l'effet agrégé est de seulement −0,042 point. Ni cela ni le résultat quotidien ne permettent de choisir l’ancienne horloge après observation. Il faudrait préenregistrer une nouvelle hypothèse sur l'heure de lecture et la tester indépendamment. Aucun nouvel ajustement, aucune donnée future ou prédiction individuelle.

Deux rejouages identiques. Rejouer avec `PYTHONPATH=. python research/trame_parallel/valid_clock_churn.py ANCIEN_H1_NPZ UTC_H1_NPZ ANCIEN_D1_NPZ UTC_D1_NPZ`.
