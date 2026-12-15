# VALID · Décaler Haar d’une heure change les décisions, sans avantage vérifié de l’ordre réel

Après [preuve de l'alias à six heures](../20261215_gram_haar_rotation_alias/REPORT.md), deux rotations hors de la base initiale changent **199/250 décisions en 2020** (+1 h/−1 h) et **152/209 en 2021**. Le décalage de six heures reproduit zéro changement de décision. Les histogrammes de rendements et le résumé commun restent strictement identiques dans les trois témoins.

| BTC hausse H+1 | 2020 | 2021 |
| --- | ---: | ---: |
| CUT | 56,825 % | 53,813 % |
| Coefficients signés, ordre réel | 56,551 % | 53,291 % |
| Témoin +1 h | 56,379 % | 53,271 % |
| Témoin −1 h | 56,505 % | 53,145 % |

Les écarts aligné contre témoin +1 h sont **+0,172 / +0,020 point** (IC95 [−0,153 ; +0,505] et [−0,251 ; +0,274]). Contre −1 h : **+0,046 / +0,146 point** (IC95 [−0,246 ; +0,355] et [−0,176 ; +0,475]). Ainsi, sortir de l’alias rend le témoin réellement différent mais ne démontre ni l’utilité directionnelle de l’ordre réel, ni un dépassement de CUT.

Rejouer au checkout avec `PYTHONPATH=. python check.py <pilote Haar épinglé> <squelette graphe H1 épinglé>` sur un fil CPU. Pas de données par cas ni de réserve.