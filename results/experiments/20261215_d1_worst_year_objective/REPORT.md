# J+1 · Favoriser l'année la plus difficile à apprendre ne bat pas TWIN

La régression qui pénalise les années d'apprentissage les plus difficiles baisse un peu la perte du pire groupe en TRAIN (0,69349 → 0,69295). **Elle ne prédit pas mieux 2020 ou 2021.** Les poids réellement appris restent proches de l'équilibre : 37,0 %, 29,0 % et 34,0 % sur 2017, 2018 et 2019.

| Précision équilibrée sur mêmes origines | 2020, 366 jours | 2021, 364 jours |
|---|---:|---:|
| TWIN | **56,70 %** | **55,84 %** |
| TWIN + modèle sur années à poids égal | 55,81 % | 55,30 % |
| TWIN + modèle pénalisant la pire année | 56,14 % | 55,03 % |
| TWIN + modèle entraîné sur 2019 seulement | 56,46 % | 52,78 % |

Face à TWIN, la variante robuste perd 0,56 puis 0,81 point ; IC95 % par mois −2,30/+0,89 et −3,58/+1,66. Elle corrige 2 puis 7 erreurs, en crée 4 puis 10. Son Brier s'améliore légèrement en 2020, puis se dégrade. Les mêmes caractéristiques ne semblent pas gagner en stabilité par ce changement d'objectif ; l'affirmation ne s'étend pas à d'autres groupes, variables ou méthodes.

Linéaire L2, 1 092 cibles TRAIN 2017–19, caractéristiques closes t−1h, correction de logit sans nouvelle sélection du seuil TWIN. Vérifications du gradient, précontrôle UTC et mutations des données futures passés. Aucune réserve ni valeur unitaire ; [protocole](PROTOCOL.md) · [code](check.py) · [métriques](metrics.json). Rejeu avec les mêmes arguments et lecteurs épinglés que [le modèle conjoint](../20261215_d1_first_cross_joint/REPORT.md).