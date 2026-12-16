# VALID · Le contexte 24 h prédit aussi la classe d’amplitude en 2019

| Quartile d’amplitude seul, fréquences mises à jour | S1, 4 344 h | S2, 4 416 h |
|---|---:|---:|
| Médiane des 24 dernières heures | **41,94 %** | **34,15 %** |
| Dernière amplitude | 38,37 % | 31,66 % |
| Contexte décalé d’une semaine | 38,08 % | 29,71 % |
| Fréquences globales | 37,32 % | 30,03 % |

Les quartiles et les états de contexte sont formés uniquement sur 17 327 heures de 2017–2018. La médiane 24 h gagne **+3,57 et +2,49 points** contre la dernière amplitude : intervalles appariés par mois **+1,42 à +5,75** et **+0,14 à +5,30**. Rappel équilibré **39,25 %/34,80 %**, contre **32,40 %/30,73 %** ; log-perte également meilleure. La version figée du contexte produit la même exactitude et ne choisit pas davantage le deuxième quartile. La mise à jour améliore légèrement ses probabilités, pas le score top-1.

Cette vérification touche une période antérieure distincte des lots 2020/2021 mais déjà exploitée dans d’autres études. C’est une transposition exploratoire, **sans direction** : on ne peut pas comparer ces pourcentages au token conjoint signe + amplitude du dernier pilote. Aucune réserve ouverte. [Protocole](PROTOCOL.md) · [Code](check.py) · [Scores](results.json), commande `PYTHONPATH=. python check.py frozen_loader.py`.
