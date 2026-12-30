# H+1 native — la semi-variation ne transporte pas d'avantage

[Protocole avant calcul](PROTOCOL.md), révision `ecb2c268c3d67302a07431ecd216e445292761f8` · [Code](run.py) · [Agrégats](metrics.json). 4/4 BA LAST/COUNT8 parent exactes, 20 nouveaux scores (24 total), 16 SHA, TRAIN 4 215, CAL 4 416, deux fenêtres MONITOR de 1 335 heures. 1 875 fixtures (625 suites, trois puissances), 364 préfixes des codes, deux replays identiques 2,686/2,427 s ; SHA256 JSON produit `2f6fb80f84fa260cf10a0aa9c2ba71552c6af811e815574d6bc6e4b6aa962ec1`. Aucun prix ou décision individuelle rendu, aucune réserve.

| Fenêtre | LAST | COUNT8 | Q | L | B | Q-COUNT | Q-LQ | Q-HALF | Q-ROT | Q-REV | Q-LAG7 | Q-OLDER |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 54,954 % | 55,268 % | 54,954 % | 54,954 % | 55,331 % | 55,525 % | 54,954 % | 55,375 % | 54,954 % | 54,954 % | 54,954 % | 54,954 % |
| 2019NovDec | 57,019 % | 57,022 % | 57,019 % | 57,019 % | 57,119 % | 56,601 % | 57,019 % | 56,235 % | 57,019 % | 57,019 % | 57,019 % | 57,019 % |

**14/20 lectures donnent exactement LAST** (aucune bascule), dont Q, L, Q-LQ et les quatre témoins de Q dans les deux fenêtres. La capacité de Q pour 2019 novembre–décembre est 57,514 % même avec labels connus et soutien double 1 335/1 335. En août–septembre, Q-COUNT 55,525 % (34 changements tous 0→1, 20 R classe1 et 14 D classe0, borne −0,119 pp LAST/−0,394 COUNT8). Sur novembre–décembre 56,601 %, 9R/15D, b−0,874 LAST. Q-HALF 55,375/56,235 %, 60R56D et 52R63D, bornes −0,775/−2,154 LAST, support complet. Le maximum de BA observé est B 57,119 % sur la deuxième fenêtre, 10R/9D, borne −0,332 LAST.

Le meilleur plafond libre et doublement soutenu de cette famille est Q-HALF 58,597 % sur la fenêtre récente, alors que le score réellement appris est 56,235 %. Ainsi ces codes, avec une décision fixe par cellule et le soutien spécifié, n'atteignent pas 60 % même sous oracle (ce n'est pas une borne générale sur toute grammaire dynamique). **0/20** bornes positives LAST et 0/20 scores ≥60 %. Aucun transfert du gain local J1, aucune nouvelle promotion. Ne pas élargir la grille de seuils après lecture de ces fenêtres.
