# H+1 : stabilité de l'arête fermante sur deux semestres TRAIN

Exécution du protocole gelé 2cab38992324a440748c67f93dbbbf43a28a2aa2. Les 16 archives natives ont les SHA attendus, 65 536 fixtures binaires passent, 60 344 ferment le masque, TRAIN 8 742 heures, deux DEV de 1 446 heures chacun. 18 évaluations dont 14 témoins réexécutés. Aucune réserve 2022–2026 ouverte.

| Bras | Août–sept. 2019 BA | Nov.–déc. 2019 BA |
|---|---:|---:|
| LAST | 54.976 % | 56.922 % |
| CLOCK | 54.976 % | 56.922 % |
| EDGE | 54.298 % | 58.147 % |
| COUNT | 54.393 % | 56.488 % |
| FIX8 | 54.976 % | 56.922 % |
| LAG | 55.152 % | 56.213 % |
| MASK | 54.565 % | 57.054 % |
| EDGE-STABLE24 | 54.565 % | 58.004 % |
| EDGE-STABLE24-MARGIN | 54.565 % | 58.004 % |

Les deux portes de stabilité prennent exactement les mêmes décisions sur ces deux fenêtres (scores, flips, réparations, dommages identiques ; comparaison agrégée, pas de prétention d'identité bit à bit sans test explicite). En novembre–décembre, 24 réparations, 8 dommages par rapport à LAST, +1,082 pp avec borne unilatérale bootstrap +0,556 pp. Face à EDGE : 14 réparations, 16 dommages, -0,143 pp, borne -0,632 pp. En août–septembre : 11 réparations, 16 dommages vs LAST, -0,411 pp, borne -1,074 pp. La stabilité intra-TRAIN n'élimine donc pas l'échec de transport, malgré un meilleur rapport réparation/dommage sur la seconde fenêtre. Pas de promotion. CUT gelé 55,308 % sur un autre support ; non comparé directement. Aucun 60 % confirmé. Prochaine hypothèse : nature de la rupture de régime évaluée uniquement sur sous-fenêtres TRAIN, sans seuil ajusté sur ce DEV réutilisé.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json)
