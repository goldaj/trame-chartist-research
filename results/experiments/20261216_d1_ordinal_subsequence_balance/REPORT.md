# J+1 — Le parcours ordinal améliore son compteur, pas TWIN deux années de suite

| Précision directionnelle équilibrée | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Signe du jour | 57,765 % | 51,751 % |
| + bilan des pas ordinaux | 55,138 % | 53,342 % |
| + préférence de sous-séquence | 56,020 % | 56,097 % |
| Témoin à rotation de 8 heures | 57,857 % | 54,693 % |

La préférence améliore descriptivement son propre contexte frugal de +0,882 [−2,510 ; +3,746] et +2,755 [−0,842 ; +5,739] points. Face à TWIN elle perd −0,631 point en 2020 puis gagne +0,400 en 2021. Elle perd face à la rotation en 2020, et les réparations/dégradations face à TWIN sont 35/42 puis 33/31. Le Brier est plus faible que TWIN sur les deux lots mais n'améliore pas le parent frugal en 2020. Aucune promotion : le signe de l'effet n'est pas stable face aux témoins nécessaires et les intervalles appariés incluent zéro contre le parent.

Préférence non neutre 354/366 et 344/365 jours ; la rotation change la préférence sur 185 et 195 jours. 1 075 origines d'initialisation, toutes les fenêtres actives. Précontrôle UTC sur trois dates et fixture avec stabilité des marges réussis. Rejouer depuis la racine des données gelées : `PYTHONPATH=. OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python check.py parent.py loader.py`, chemins adaptés. Empreinte du pack H1 ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546, parents vérifiés dans le code. Réserve fermée.