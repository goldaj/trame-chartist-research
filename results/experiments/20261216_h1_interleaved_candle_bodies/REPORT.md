# H+1 — Le dernier entrelacement de corps ne dépasse pas CUT

| Précision directionnelle équilibrée | 2020 | 2021 |
|---|---:|---:|
| CUT | 56,830 % | 53,807 % |
| Compte d'entrelacements | 55,977 % | 54,054 % |
| + signe du dernier entrelacement | 56,122 % | 53,561 % |
| Témoin à rotation de 4 | 56,217 % | 53,281 % |

L'ordre réel change le token face à la rotation dans 2 883 et 2 828 des 8 760 heures, sans gain répliqué. Le compte seul fait +0,247 point face à CUT en 2021, IC mensuel [−0,804 ; +1,479], et perd −0,853 point en 2020. Pour le dernier entrelacement, 440 corrections et 503 dégradations puis 811 et 833, Brier plus élevé que CUT les deux années. Pas de promotion : l'entrelacement fréquent n'indique pas quand changer de prédiction.

Fixt. synthétique et causalité du parent passées ; 26 279 origines d'initialisation et toutes les heures des deux lots actives. Rejouer depuis la racine des données gelées : `PYTHONPATH=. OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python check.py parent.py loader.py`, chemins adaptés au rangement. Empreinte du pack H1 ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546, parents vérifiés dans le code. Réserve fermée.