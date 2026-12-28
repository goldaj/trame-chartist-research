# H+1 — transport des distances et votes d'analogues disjoints

[Protocole](PROTOCOL.md) épinglé à 3d86e0cd405550b2401b06c130367701629e627e avant calcul, clarification du support avant fit. 16 SHA, 1 048 576 fixtures Python vectorisées indépendamment du code JS : les sept décomptes de distinctions reproduisent exactement les deux lots J1. Première invocation arrêtée lors de la normalisation du témoin historique (division en place d'un tableau entier) ; correction en flottants sans changer le calcul ni le protocole, avant obtention de tout score. 2/2 LAST anciens reproduits (55,058/56,932), support nouveau : 8 739 TRAIN et 1 443 + 1 443 DEV, une origine de moins par segment pour disposer de vingt signes réels.

| Bras | Août–sept. BA % | Borne vs LAST pp | Nov.–déc. BA % | Borne vs LAST pp |
|---|---:|---:|---:|---:|
| LAST | 55.099 | 0.000 | 56.902 | 0.000 |
| WORD | 54.484 | -1.760 | 55.611 | -2.530 |
| MIN | 55.145 | -0.214 | 56.687 | -0.518 |
| TIES | 55.099 | 0.000 | 56.902 | 0.000 |
| NEAREST | 55.099 | 0.000 | 56.902 | 0.000 |
| MIN-TIES | 54.960 | -0.523 | 56.906 | -0.335 |
| MIN-NEAREST | 55.217 | -0.140 | 56.759 | -0.423 |
| FIRST-DIST | 55.099 | 0.000 | 56.902 | 0.000 |
| REVERSE-MIN | 54.785 | -0.712 | 56.769 | -0.412 |
| COMP-MIN | 55.099 | 0.000 | 56.902 | 0.000 |
| FIRST-VOTE | 55.099 | 0.000 | 56.902 | 0.000 |
| ALL | 55.099 | 0.000 | 56.902 | 0.000 |
| CLOSE | 55.099 | 0.000 | 56.902 | 0.000 |
| FAR | 55.099 | 0.000 | 56.902 | 0.000 |
| SIGNED | 55.099 | 0.000 | 56.902 | 0.000 |

**Aucun des cinq votes ne change une décision par rapport à LAST, sur les deux fenêtres.** Les émissions CLOSE/ALL diffèrent pourtant sur 366 puis 429 origines, SIGNED/CLOSE sur 331 puis 340 : distinctivité grammaticale sans incidence du lecteur. MIN-NEAREST 55,217 % en août-septembre vs LAST55,099 %, borne −0,140 pp ; MIN-TIES 56.906 en novembre-décembre vs LAST 56.902, borne −0,335 pp. Le transport des familles J1 échoue donc aussi à H1, sans prétendre qu'aucune autre tête ne pourra les exploiter. Aucun 60 % confirmé, aucun ajustement sur DEV, réserve fermée. 30 évaluations nouvelles et deux replays de contrôle séparés. [Agrégats](metrics.json), [code](run.py) : mêmes quatre répertoires natifs que les précédents pilotes horaires ; aucun téléchargement ni prix/poids/prevision individuelle publié.
