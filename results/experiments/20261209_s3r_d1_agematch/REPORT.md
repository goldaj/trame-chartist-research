# D1-739 · AGEMATCH — plus ancien ou simplement plus de jours ?

D1-732 avait gagné presque un point en passant de 705 jours récents à 1 433 jours d’entraînement. On garde exactement la même coupe ANAGRAMCUT et on remplace des jours récents par des jours anciens sans augmenter l’effectif. Les dates sont choisies par rang chronologique mécanique, sans regarder leur rendement ni le test.

| Même MONITOR, 1 826 jours | Jours TRAIN avant 2015 / total | Direction J+1 équilibrée |
|---|---:|---:|
| TWIN | — | 54,521 % |
| TRAIN 2015–16 | 0 / 705 | 53,021 % |
| TRAIN ancien seul | 705 / 705 | 53,504 % |
| Mélange à effectif égal par époque | 352 / 705 | 51,471 % |
| Sous-échantillon uniforme du TRAIN long | 358 / 705 | 53,750 % |
| TRAIN long complet | 728 / 1 433 | 54,013 % |

Le mélange à effectif égal ne reproduit pas le gain : **−1,550 point** face au TRAIN récent (IC [−3,438 ; +0,413]). Le long complet est **+2,542 points** au-dessus de ce mélange (IC [+0,956 ; +4,171]). Mais un sous-échantillon de même taille et de composition d’âges presque identique fait déjà **53,750 %**, soit **2,279 points** de plus que le mélange choisi. Il serait donc imprudent d’attribuer l’écart uniquement à l’âge ou uniquement à la quantité : le choix des dates compte aussi. Tous les bras restent sous TWIN. La suite utile serait une famille de sous-échantillons par blocs, gelée d’avance, non l’optimisation de celui-ci.

[Protocole avant exécution](PROTOCOL.md), [code](../../../research/token_grammar/agematch_d1_739.py), [agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/agematch_d1_739.py d1_739/a`. Pas d'ordre, pas de réserve 2022–26, pas de nouvelle grammaire.
