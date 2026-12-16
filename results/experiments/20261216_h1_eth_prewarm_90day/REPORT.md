# H1 — 90 jours de mémoire : plus de persistance, pas de gain répété sur CUT

L’amorce octobre–décembre a fourni **2 164 heures admissibles**, contre **728** pour décembre et zéro à froid. Les trois codes ont gardé une trace de l’amorce sur 2 130 probabilités au lieu de 734 sur la fenêtre 30 j. Les comparaisons sont sur les mêmes origines (744 en janvier, 2 184 au T1, 8 760 par année). Les tests d’expiration ont passé : pour une fenêtre donnée, aucun effet de l’amorce ne reste en 2021.

| Bras H+1 | Janvier 2020 | T1 2020 | 2020 | 2021 |
|---|---:|---:|---:|---:|
| CUT local | 57,765 % | 54,850 % | **56,830 %** | 53,807 % |
| Décalage ETH/BTC 30 j, décembre | 57,885 % | 54,306 % | 55,966 % | 53,380 % |
| Décalage ETH/BTC 90 j, décembre | 57,987 % | 54,896 % | 56,392 % | 53,582 % |
| Décalage ETH/BTC 90 j, octobre–décembre | 57,405 % | 54,671 % | 56,345 % | 53,582 % |
| Rotation témoin 90 j, octobre–décembre | 58,612 % | 54,900 % | 56,591 % | 53,863 % |
| Alignement simultané 90 j, octobre–décembre | 57,674 % | 53,986 % | 56,366 % | 53,883 % |

La rotation témoin est indiquée séparément, pas comme un candidat retenu. Allonger la mémoire améliore la précision brute de plusieurs bras comparés à leur fenêtre 30 j, mais ajouter octobre–novembre ne dépasse pas décembre seul pour le vrai décalage. Le Brier du décalage 90 j pleine amorce s’améliore face au démarrage à froid, pas face à CUT (0,244533 vs 0,244244 en 2020 ; 0,248505 vs 0,248220 en 2021). Les deux petits dépassements directionnels 2021 concernent l’alignement simultané et la rotation, sans gain Brier ni réplication 2020. Pour la rotation, le gain d’amorce 2020 contre son propre froid est de +0,031 point, intervalle mensuel exploratoire [−0,130 ; +0,182]. Ne pas choisir une fenêtre sur ces scores.

Même score-before-update ; les résidus sont calculés contre CUT, pas contre le modèle mis à jour. Pas d’accès à la réserve. Rejouer avec les [entrées épinglées du parent](../20261216_h1_eth_relative_prewarm_december2019/REPORT.md) et les [archives WORLD](../20261216_world_eth_cover_july_and_autumn/REPORT.md) dans leur cache : `PYTHONPATH=. python check.py frozen_parent.py frozen_loader.py`. Le nombre total du T1 est donné selon la grille UTC 2020; les trous de données ne suppriment pas les origines CUT.
