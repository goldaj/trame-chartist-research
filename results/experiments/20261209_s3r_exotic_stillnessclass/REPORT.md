# H1-786 · STILLNESSCLASS

Une minute plate n'est pas nécessairement inactive : sur 43 056 fenêtres ajustées, 62,64 % contiennent une minute plate **avec** volume et 38,38 % une minute plate **sans** volume enregistré. Comptes sur fenêtres : 182 097 minutes plates actives et 82 086 à volume nul. Les 60 minutes précédant l'origine (dernière close une minute avant) sont toutes présentes dans les 43 800 origines. On n'attribue aucune causalité de marché au zéro de l'archive.

| Variante | Exactitude équilibrée | Corrections / dégradations |
|---|---:|---:|
| CUT | 55,714 % | 0 / 0 |
| Plat typé par volume | 55,606 % | 600 / 648 |
| Types tournés parmi les plats | 55,601 % | 600 / 650 |
| Plat non typé | 55,611 % | 596 / 642 |

Le typage change 40 directions face au socle, et seulement six face au témoin à étiquettes tournées. Écart −0,108 point à CUT (IC apparié mensuel [−0,307 ; +0,079]) ; Brier 0,245357 vs CUT 0,245642, mais tourné pratiquement identique. Le fait de distinguer deux états observés ne les rend pas utiles pour la direction sur ce lot.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/stillnessclass_h1.py) · [Métriques et empreintes](metrics.json). Deux lectures identiques avec l'archive M1 épinglée (13,83 et 13,23 s) : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar python -m research.token_grammar.stillnessclass_h1 exotic786/a`, puis `b`. Prédictions individuelles privées, réserve fermée.
