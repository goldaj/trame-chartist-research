# H+1 · La pondération des épisodes supprime la plupart des décisions nouvelles

[Protocole avant score](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 16 SHA, 4 179 fixtures, 364 préfixes, deux replays identiques octet pour octet. 4 215 origines TRAIN, 2 380 épisodes, 1 107 répétés, maximum 8 origines par épisode. Masse classe 0/1 d'origine 2 127/2 088 ; EPISODE 1 189,694/1 190,306 ; NORMALIZED restaure exactement la masse d'origine, SHRINK la masse épisode sans redistribution intra-classe.

| Fenêtre / famille | ORIGIN | EPISODE | NORMALIZED | SHRINK |
|---|---:|---:|---:|---:|
| 2019AugSep / LAST | 54,954 | 54,954 | 54,954 | 54,954 |
| 2019AugSep / COUNT | 55,268 | 54,954 | 55,268 | 55,268 |
| 2019AugSep / LEN-BAG | 54,916 | 54,954 | 54,882 | 54,988 |
| 2019AugSep / FULL | 54,482 | 54,954 | 54,882 | 54,554 |
| 2019AugSep / ROT | 54,367 | 54,954 | 54,882 | 54,439 |
| 2019NovDec / LAST | 57,019 | 57,019 | 57,019 | 57,019 |
| 2019NovDec / COUNT | 57,022 | 57,019 | 57,022 | 57,022 |
| 2019NovDec / LEN-BAG | 55,901 | 57,019 | 57,019 | 55,901 |
| 2019NovDec / FULL | 56,341 | 57,019 | 57,019 | 56,341 |
| 2019NovDec / ROT | 56,141 | 57,019 | 57,019 | 56,141 |

**Conclusion.** EPISODE ramène les cinq familles exactement aux mêmes décisions que LAST-ORIGIN dans les deux fenêtres (54,954 et 57,019 %), pas nécessairement aux mêmes probabilités. NORMALIZED reproduit cette contraction pour FULL et ROT à une seule bascule nuisible près en août–septembre. SHRINK ne change qu'une décision de FULL en août–septembre (une réparation) et aucune en novembre–décembre. Ainsi le rééquilibrage à l'intérieur de chaque classe, et non uniquement la force relative du lissage, explique largement la suppression des bascules.

FULL-EPISODE améliore FULL-ORIGIN de +0,472/+0,678 pp (60R54D puis 53R44D), bornes −0,660/−0,303 pp. Mais il n'ajoute aucune nouvelle décision utile à LAST. FULL-NORMALIZED et ROT-NORMALIZED ont zéro différence dans les deux fenêtres ; le contenu ordonné n'apporte donc rien à ces décisions après contrôle. COUNT-NORMALIZED conserve 4R0D puis 1R1D comme l'origine, sans transport robuste.

**Décision :** préserver le groupement causal des épisodes comme garde contre le surcomptage, sans le présenter comme un progrès prédictif. 40 scores (10 bras ORIGIN rejoués, 30 variantes), pas de nouveau choix sur MONITOR, réserve fermée. Parité arrondie des repères et FULL avec le parent. Pas de données individuelles.
