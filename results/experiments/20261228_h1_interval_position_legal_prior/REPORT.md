# Sensibilité au support légal du mot de position H+1
Protocole 115d8eae1dc45d3830bb0058098a3abfe80d7eaf, 8748 configurations mot×dernier signe, 8749 TRAIN, deux DEV 1453 heures, 7 ajustements et 14 évaluations sur dates déjà vues. 88/162 cellules COUNT, 130/486 JOINT légales après contrainte du dernier signe ; tous les états historiques respectent ce support.
 
| Règle | BA août-sept. | BA nov.-déc. | Changements vs NOM | NLL août-sept. | NLL nov.-déc. |
|---|---:|---:|---:|---:|---:|
| LAST | 54.907 % | 57.060 % | 0/0 | 0.6886583 | 0.6832966 |
| COUNT-NOM | 55.187 % | 58.093 % | 0/0 | 0.6882980 | 0.6815021 |
| COUNT-LEGAL | 55.187 % | 58.093 % | 0/0 | 0.6882882 | 0.6815009 |
| COUNT-EQUAL-CELL | 55.187 % | 58.093 % | 0/0 | 0.6882980 | 0.6815021 |
| JOINT-NOM | 54.849 % | 57.951 % | 0/0 | 0.6900942 | 0.6860935 |
| JOINT-LEGAL | 54.849 % | 57.951 % | 0/0 | 0.6892346 | 0.6860520 |
| JOINT-EQUAL-CELL | 54.849 % | 57.951 % | 0/0 | 0.6900943 | 0.6860935 |

**Conclusion.** Les trois bras NOM reproduisent exactement les BA agrégées du lot préalable. Dans ce replay apparié, les corrections légales à masse totale égale ou masse par cellule égale produisent **zéro changement de décision** sur les deux fenêtres. JOINT-LEGAL déplace pourtant la probabilité jusqu'à 2,068 points en première fenêtre et 0,246 en seconde, et NLL diminue légèrement. COUNT-LEGAL diffère jusqu'à 0,1255 point. EQUAL-CELL isole la suppression de masse impossible sans augmentation par cellule ; faible variation de normalisation et aucune direction différente. Ainsi la masse impossible n'explique pas l'absence de gain directionnel de ce lot. Ce n'est pas une conclusion sur toutes les grammaires ; pas de validation hors échantillon indépendante, pas de 60 % confirmé. Aucun retuning. 
Sources natives Bitstamp épinglées, aucun téléchargement. Recherche historique personnelle non commerciale, aucune donnée brute, décision individuelle, ni poids publiés. Reproduire `python run.py <dir2018H1> <dir2018Q3> <dir2018Q4> <dir2019>`. Réserve fermée.
