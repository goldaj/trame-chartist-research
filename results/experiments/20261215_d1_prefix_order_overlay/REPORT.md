# J+1 : l’ordre filtré est descriptivement plus fiable, pas plus prédictif

Minuit vérifié, OHLC/TWIN et les 1 826 origines reproduits. Pour décrire l’ordre final des extrêmes du chemin cumulé open–close sans gaps, le préfixe 22/24 non filtré se trompe 62 fois ; le filtre s’exprime sur 587 jours et se trompe 3 fois. Prévoir la direction du jour suivant est une autre tâche.

| Bras | BA |
|---|---:|
| TWIN | 54,521 % |
| OHLC | 54,410 % |
| Préfixe non filtré | 53,910 % |
| Préfixe filtré | 53,597 % |
| Ordre final | 53,275 % |

Le préfixe filtré effectue 36 réparations et 52 dégâts contre TWIN. Écart de BA : −0,924 point, IC95 [−2,239 ; +0,280]. Brier légèrement meilleur (0,247631 contre 0,247736), mais sans progression de la direction à seuil gelé ; aucune promotion. Réserve fermée.
