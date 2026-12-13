# J+1 — l'ordre rendement/volume change l'aire, pas le verdict

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json)

Dans quatre blocs de six heures déjà closes, l'aire signée de la boucle décrit quand le volume s'accumule par rapport au rendement net. Faire tourner les **paires** de trois positions conserve les points de départ et d'arrivée, les distributions et l'association rendement/volume de chaque heure. Les aires changent sur **1 826/1 826 jours**, mais seulement **68 décisions** distinguent le vrai du témoin tourné.

| Lecture | Précision équilibrée | Corrections / dégradations vs TWIN |
|---|---:|---:|
| TWIN | 54,521 % | — |
| Marges seules | 53,240 % | 56 / 81 |
| Quatre aires observées | 53,342 % | 57 / 80 |
| Quatre aires tournées | 53,308 % | 60 / 83 |

Le contraste nominal de **+0,034 point** face à la rotation ne démontre aucun bénéfice du véritable ordre. Le Brier des aires réelles est également légèrement moins bon que celui du témoin, et aucun bras ne bat TWIN. Il s’agit du volume de bougies, pas du sens exact des transactions. Fixtures de conservation, non-affinité et mutation future vérifiées ; référence et répliques exactes. Pas de nouveau paramètre, réserve fermée.