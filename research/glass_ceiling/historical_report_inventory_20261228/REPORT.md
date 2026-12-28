# Inventaire metadata — extension de la file historique

Snapshot 2e8db81b333f3fc7afa33aa2eb24cf7d0d4778a4, arbre experiments a69e47f3cdce7afbce079fa99cb85be6d40352f7. L'arbre direct contient 8 440 entrées, dont 8 439 répertoires ; ce nombre ne compte pas les rapports ni les simulations. L'arbre récursif complet (36 371 entrées, truncated=false) contient **8 401 chemins REPORT.md** dans results/experiments. Parmi les 8 324 rapports sous répertoires datés 6–19 décembre, les 1 971 indexés dans STATUS ont tous été retrouvés exactement et intégralement relus auparavant. **6 353 autres rapports historiques ne figuraient pas dans cette première file.** Ces dates désignent les dossiers de rapport, pas leur couverture d'entraînement ; l'éligibilité scientifique au pré-2022 doit être contrôlée avant lecture des résultats. Il peut exister aussi des rapports hors results/experiments et d'autres noms de fichiers ; ceci ne prétend pas inventorier toutes les recherches.

| Date du dossier | REPORT.md | Premier index | Non indexés |
|---|---:|---:|---:|
| 20261206 | 281 | 42 | 239 |
| 20261207 | 532 | 220 | 312 |
| 20261208 | 550 | 435 | 115 |
| 20261209 | 426 | 346 | 80 |
| 20261210 | 770 | 309 | 461 |
| 20261211 | 1347 | 487 | 860 |
| 20261212 | 594 | 0 | 594 |
| 20261213 | 728 | 0 | 728 |
| 20261214 | 1174 | 0 | 1174 |
| 20261215 | 947 | 0 | 947 |
| 20261216 | 542 | 4 | 538 |
| 20261217 | 117 | 11 | 106 |
| 20261218 | 73 | 5 | 68 |
| 20261219 | 243 | 112 | 131 |

Le connecteur a renvoyé un transport fermé pour le grand arbre ; une lecture publique bornée des seules métadonnées Git a réussi et a vérifié l'absence de troncature. Pas de contenu de rapport, métrique, fichier de données ou prix lu dans cette tâche. [Script de comparaison](inventory.py), [agrégats](metrics.json), [première synthèse](../historical_report_review_20261227/SYNTHESIS.md). La file supplémentaire est ordonnée comme l'arbre Git et épinglée par chemin et SHA, empreinte SHA-256 du JSON 079b0883a7e8525538719eaad78935d86597691f443cd8fc6d71c975c3403a8a. Ne traiter qu'en lots bornés, vérifier périmètre et source, ne pas répéter les rapports déjà lus ; une publication qui cite la réserve comme fermée est acceptable, une mesure portant sur réserve non. Reprendre par les plus anciens, et intégrer les résultats significatifs au bilan unique quotidien sans interrompre les autres recherches.
