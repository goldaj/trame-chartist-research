# H1 · Le signal de volatilité n’est pas confirmé en séparant les demi-journées

Protocole préalable 8f91196f1fc504deb500876e976e7482fcebb5c5. 498 publications TRAIN (11 952 heures), 751 MONITOR (18 011 heures éligibles sur 26 279), repli CUT ailleurs. Fenêtre de 24 h par publication présumée à minuit New York le lendemain. Poids de fit exactement comparable à l'horaire sur ce TRAIN, avec 24 heures par publication. Pas de certification de réception.

| Bras | Précision équilibrée | Corrections / nouvelles erreurs |
|---|---:|---:|
| CUT | 55,964 % | — |
| Âge seul | 55,959 % | 60 / 61 |
| Variations constantes | 55,926 % | 188 / 199 |
| Effets séparés avant/après 12 h | 55,970 % | 265 / 264 |
| Frontière cyclique témoin (+6 h) | 55,938 % | 399 / 406 |

Le meilleur point estimé n’ajoute que 0,005 point à CUT ; quantiles mensuels appariés [−0,147 ; +0,164] point. Dans la deuxième moitié, 134 réparations contre 124 dégradations ; le premier bloc en perd neuf. Le meilleur Brier est celui de l'additif, qui est moins bon en direction. Ni amélioration confirmée ni ouverture de la réserve.
