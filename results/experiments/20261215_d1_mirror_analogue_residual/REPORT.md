# D1 · Retourner un analogue baissier ne rend pas sa correction transférable

Mot des douze rendements quotidiens BTC Bitstamp. Le voisinage compte au plus une fenêtre par intervalle de douze jours et exige 24 voisins dans le passé ; l’expert conserve TWIN si ce nombre n’est pas atteint (aucun ajustement en 2017, 19 jours modifiés au sens support d’ajustement pour le miroir en 2018). En 2019–21 environ une moitié des voisins de la méthode miroir a été choisie via son opposé. Trois prédictions sur les mêmes 1 826 dates, utilisation des vrais résidus historiques TWIN, pas de réutilisation des labels du lot évalué.

| Bras | Précision équilibrée | Réparées / dégradées | Brier |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0 / 0 | 0,247736 |
| Analogues directs | 53,902 % | 132 / 144 | 0,247853 |
| Analogues miroir, résidu inversé | 52,944 % | 108 / 135 | 0,248257 |
| Mêmes voisins miroir, résidu intact | 53,639 % | 107 / 122 | 0,247754 |

Le modèle miroir perd **1,576 point** contre TWIN (IC95 mensuel [−3,352 ; −0,109]), sans gain même par rapport au témoin à voisins identiques. Une forme symétrique peut conserver des résidus asymétriques ; la fixture géométrique ne prouve pas une symétrie prévisionnelle. Échelle, horizon UTC et mutation future contrôlés. Aucun paramètre réoptimisé, données et décisions individuelles non publiées, réserve fermée.

Exécution dans le corpus : `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python check.py`. Empreintes et ventilation annuelle dans metrics.json.
