# H1 · L’ordre minute bat son témoin inversé, mais pas CUT de façon établie

Protocole préalable 5544fd4d55e8d78c5e5a107cb4d6a402fae7c413. Bitstamp historique, 8 755 heures TRAIN 2020 et 8 759 MONITOR 2021, toutes appariées. Seuil de passage établi avant l'heure étudiée par la volatilité réellement observée pendant l’heure précédente. Première traversée réelle 4 072 heures, contre 4 142 pour l’ordre inversé ; 2 320 signes ou présences différents, 4 868 rangs différents, mais seulement **192** prévisions finales divergentes entre bras d'ordre.

| Bras | Précision équilibrée | Corrections / nouvelles erreurs |
|---|---:|---:|
| CUT | 53,813 % | — |
| Bilan minute | 53,745 % | 109 / 115 |
| Bilan et extrêmes | 53,793 % | 123 / 124 |
| Plus premier rang et signe ordonnés | 53,867 % | 141 / 135 |
| Premier rang et signe inversés, bilan et extrêmes intacts | 53,626 % | 123 / 139 |

Le vrai ordre bat son témoin de +0,241 point, quantiles 5–95 % appariés par mois [+0,050 ; +0,413]. Mais contre CUT l’écart n’est que de +0,054 point, intervalle [−0,326 ; +0,524], et le Brier est meilleur pour le témoin inversé. C'est un signal de structure à reproduire sur une autre cohorte, pas un gain fiable de prévision. Réserve fermée.
