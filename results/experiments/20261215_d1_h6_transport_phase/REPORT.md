# D1 · Le transport des quarts de journée ne confirme pas l’avantage d’alignement

Les quatre distances de distribution entre phases UTC consécutives distinguent toutes les fenêtres du témoin à rotation de 12 h. La mesure sans phase et l’information passée globale sont conservées. Deux jours entiers clôturés, contrôle de minuit réussi.

|  | 2020, 366 jours | 2021, 365 jours |
| --- | ---: | ---: |
| TWIN | 56,652 % | 55,698 % |
| Résumé et transport global | 57,725 % | 52,394 % |
| Phases de six heures alignées | 58,048 % | 54,601 % |
| Phases tournées de douze heures | 58,522 % | 52,970 % |

Le candidat aligné fait **−0,474 point** face au témoin en 2020 (IC95 [−2,272 ; +1,139]) et **+1,631 point** en 2021 [−1,053 ; +4,434]. Face à TWIN, **+1,396 puis −1,097** point, IC95 [−2,551 ; +4,852] et [−3,632 ; +1,635]. Il répare 18 puis 16 décisions et en dégrade 15 puis 20. L’alignement, utile face au témoin H1 une année seulement, ne montre pas de bénéfice directionnel reproduit à J+1 non plus.

Rejouer au checkout avec `PYTHONPATH=. python check.py <squelette D1 épinglé>` sur un fil CPU. Pas de prix ni de données par cas, réserve fermée.