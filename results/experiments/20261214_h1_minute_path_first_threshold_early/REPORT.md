# H1 · L’avantage de l’ordre minute n’est pas reproduit de façon concluante sur 2019

Protocole préalable cfa1b1501ce28af25982acd0760b82216d509b55. Même règle que le pilote 2020→21, sans retouche du seuil ni des descripteurs. 17 516 heures TRAIN 2017–18, toutes les 8 759 origines horaires 2019 à cible encore dans l’année, fenêtres minutes toutes appariées. La dernière origine de décembre dont la cible tombe à minuit 2020 est exclue de la métrique.

| Bras | Précision équilibrée 2019 | Corrections / nouvelles erreurs |
|---|---:|---:|
| CUT | 57,277 % | — |
| Bilan minute | 57,100 % | 83 / 99 |
| Bilan et extrêmes | 57,140 % | 150 / 156 |
| Plus rang et signe ordonnés | 57,181 % | 169 / 171 |
| Premier rang et signe inversés | 57,083 % | 157 / 168 |

Le vrai ordre n’a pas changé le signe du delta contre le témoin : +0,099 point en 2019 (171 décisions différentes), mais l’intervalle mensuel [−0,209 ; +0,412] inclut zéro, contrairement au pilote 2021 [ +0,050 ; +0,413 ]. Face à CUT, −0,096 point [−0,502 ; +0,293] et Brier un peu plus élevé. Pas de confirmation du gain, ni validation d’un modèle TRAME indépendant ; réserve intacte.
