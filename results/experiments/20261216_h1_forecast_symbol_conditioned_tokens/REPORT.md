# H1 — Laisser CUT décider des frontières ne rend pas sa direction plus précise

| Découpage | 2020 | 2021 |
|---|---:|---:|
| CUT local | **56,830 %** | 53,807 % |
| Frontières quand l’expert change de signe | 56,199 % | 53,540 % |
| Quand le rendement réalisé change de signe | 56,225 % | 53,490 % |
| Toutes les trois heures | 56,192 % | 53,534 % |
| Frontières de l’expert tournées de quatre pas | 56,144 % | **53,907 %** |

Le découpage piloté par l’expert donne un symbole différent du découpage de prix dans 5 918 et 6 217 fenêtres, sans se démarquer par la précision. Il modifie 781 et 1 428 décisions, dont 363/702 corrections et 418/726 nouvelles erreurs. Seule la rotation, qui casse l’emplacement réel des frontières, dépasse CUT sur une année, de 0,10 point; le Brier du bras expert reste au-dessus de CUT. Cohorte de 8 760 origines par année, variables actives pour 8 747 et 8 760. Même seuil CUT, même ALPHABET de sortie et même apprentissage de résidus, mais les horloges peuvent produire des fréquences de coupe différentes.

Préfixes et unité de prix contrôlés, repère coupé à la dernière bougie sûre, rotation témoin dans les douze pas déjà visibles. Réserve fermée. `PYTHONPATH=. python check.py frozen_parent.py frozen_loader.py`, [références d’entrée](../20261216_h1_eth_prewarm_90day/REPORT.md). [Protocole](PROTOCOL.md) · [Code](check.py) · [Scores](results.json).
