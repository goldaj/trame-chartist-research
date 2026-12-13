# VALID · 61 % de l’avantage apparent vient de jours où le token est identique

Les sorties du pilote J+1 (365 jours) sont reproduites sans changement d’ajustement : **55,309 %** avec intervalles réels, **52,567 %** avec intervalles constants, **55,698 %** pour TWIN. Décomposition de l’écart réel–constant sur le même support :

| Différence de représentation en fin de fenêtre | Jours | Réparations / dégâts contre le témoin fixe | Contribution au delta de BA |
|---|---:|---:|---:|
| La présence d'un token change | 18 | 2 / 4 | −0,562 pt |
| Présents tous deux, signe ou âge différent | 84 | 9 / 3 | +1,631 pt |
| Token identique, y compris les deux absents | 263 | 13 / 7 | +1,672 pt |

Les jours identiques expliquent **61,0 %** du delta nominal : le réajustement des deux modèles rend leurs votes différents malgré un token identique. Choisir le bras réel uniquement lorsque le token diffère redescend à **53,637 %** (51 réparations, 58 nouvelles erreurs face à TWIN). Ce n'est pas une nouvelle règle promue ; cela borne l'interprétation du comparatif initial. Une partie du gain est localisée au dernier signe/âge lorsqu’un token existe des deux côtés, mais demeure exploratoire. Trois fixtures UTC et les six comptes d'origine concordent. Aucun prix individuel, recalage sur MONITOR ou réserve. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
