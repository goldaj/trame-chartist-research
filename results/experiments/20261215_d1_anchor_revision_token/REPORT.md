# D1 · Déplacer l’ancre change la grammaire, pas la qualité de prévision

Sur 1 826 jours BTC Bitstamp, l’ancre gelée à l’armement produit **252 retours**, l’ancre mise à jour **294**. Parmi les retours du bras mobile, **117** auraient manqué la bande de l’ancre d’armement au moment de la clôture du motif. Les champs du mot diffèrent sur 188 jours. Ce compte ne veut pas dire que le cours est resté immobile, que les événements sont classés ex post, ou que 117 prévisions changent.

| Bras | Précision équilibrée | Réparées / dégradées vs TWIN |
|---|---:|---:|
| TWIN | 54,521 % | 0 / 0 |
| OHLC | 54,410 % | 0 / 2 |
| Ancre gelée | 54,410 % | 0 / 2 |
| Ancre mise à jour | 54,360 % | 0 / 3 |
| Déplacement d’ancre seul | 54,410 % | 0 / 2 |

Le passage à l’ancre mobile ne répare aucune décision TWIN ; gain −0,161 point, IC95 mensuel [−0,365 ; 0,000]. Brier légèrement meilleur (0,2477339 contre 0,2477358), pas de gain directionnel. 1 706 jours ajustables après TRAIN minimum et embargo ; les autres restent TWIN. La fixture montre une clôture différente avec la même trajectoire, contrôles UTC et données futures réussis. Aucun réglage après lecture, aucune réserve ouverte.

Depuis la racine du corpus, exécuter `PYTHONPATH=. python check.py chemin/20261215_d1_extrema_timestamps/check.py` en CPU mono-thread. Les empreintes et agrégats sont dans metrics.json ; aucun prix ou résultat individuel diffusé.
