# D1-843 · DIALECTSWAP
Une heure bouclée choisit la règle de découpe pour l’heure suivante. Après une majorité de concordances corps/mèche, attendre trois oppositions consécutives ; sinon attendre trois concordances. Le choix reste figé jusqu’à la fin de l’heure et aucun morceau passé n’est réécrit. [Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/dialectswap_d1_843.py) · [Agrégats](metrics.json).

Sur **1 826 jours**, **1 696 fermetures M1**. Le modèle dynamique atteint **53,081 %**, contre **54,521 % TWIN**, écart −1,440 point (IC mois [−3,009 ; +0,129]). Fixer la concordance fait **54,124 %** ; fixer l’opposition 53,249 % ; alterner sans regarder la bougie 53,216 % ; choisir la règle inverse 52,115 %. Avec TRAIN court, le principal donne 52,985 % ; avec M5 longue 52,910 %, sur 1 743 fermetures (1 629 d’origines communes).

La bascule a effectivement changé la grammaire sur un passé clos, mais cette règle de routage n’ajoute pas de précision à la cible. 461 fermetures en TRAIN long contre 224 en court. TWIN si pas de mot ; tests synthétiques sur causalité et neutralité, deux replays CPU finaux identiques, données/individus privés et réserve 2022–26 fermée.
