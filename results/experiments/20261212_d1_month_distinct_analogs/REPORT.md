# J+1 : diversifier les mois des analogues ne bat pas TWIN
1 826 cibles 2017–21 ; mêmes formes de séance, même nombre de voisins (16), même seuil et qualité de TRAIN.

| Variante | BA | Mois distincts médians | Rang du dernier voisin (médiane) | Corrections / dégradations |
|---|---:|---:|---:|---:|
| TWIN | 54,521 % | — | — | — |
| 16 voisins bruts | 51,682 % | 15 | 16 | 217/265 |
| 16 mois distincts | 51,445 % | 16 | 18 | 210/262 |
| 16 groupes artificiels | 50,741 % | 15 | 17 | 216/280 |

Mois distincts vs TWIN : −3,076 points, IC mensuel apparié [−5,363 ; −0,776]. Vs voisinage brut : 138 décisions différentes, IC [−1,333 ; +1,027]. La fenêtre de recherche foncièrement invariante à la taille montre déjà 15 mois médians sur les 16 voisins bruts; forcer un mois par analogie ne change que peu la diversification. Des mois distincts n'impliquent pas l'indépendance économique de ces analogues. Aucun candidat retenu. Tests du sélecteur et de l'antériorité, garde UTC avant fit. Réserve fermée.

Rejouer depuis le bac `OPENBLAS_NUM_THREADS=1 python /chemin/check.py`, mêmes helpers TWIN/métriques que [l'essai antérieur](../20261212_d1_temporal_coefficient_agreement/REPORT.md), fonctions de forme d'ANALOG déjà dans le dépôt. Empreinte pinned dans le code.
