# H+1 — L'aire de la courbe minute ne gagne pas à être découpée en demi-heures

| Précision directionnelle équilibrée | 2020 | 2021 |
|---|---:|---:|
| CUT | 56,830 % | 53,807 % |
| Déplacement et aire résiduelle totale | 56,462 % | 54,053 % |
| + ordre de l’aire entre les demi-heures | 55,983 % | 53,800 % |
| Témoin à chemin déphasé | 56,606 % | 53,966 % |

Malgré 5 905 et 5 926 différences de code induites par la rotation, l'ordre réel n'aide ni face au modèle aire seule ni face au déphasage. Corrections/dégradations face à CUT : 355/426 puis 730/731. Le Brier est plus mauvais que celui de CUT dans les deux lots lorsque l'ordre des demi-heures est ajouté ; l'aire seule a un léger avantage directionnel descriptif en 2021 (+0,246 point, IC [−0,735 ; +1,238]), sous CUT en 2020. Aucune promotion.

8 756 origines initiales, toutes les fenêtres M1 de test actives. Fixtures de renversement du parcours, invariance d'unité et causalité du parent passées. `PYTHONPATH=. OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python check.py parent.py loader.py` depuis racine des données gelées avec chemins adaptés. Empreintes H1/M1 et parents contrôlées dans le code. Ni réserve ni données individuelles publiées.