# J+1 : le mélange fixe échange du score 2021 contre du score 2020
[Protocole](PROTOCOL.md) · [Agrégats d'entrée](../20261219_d1_native_training_duration/aggregate.json) · `node compute.js FICHIER_AGREGATS`. Pas d'apprentissage, deux sorties identiques et grille à 101 poids par paire sous la frontière exacte calculée. Les poids sont des probabilités théoriques indépendantes de la date, de la prévision et de l’issue, pas un plan sélectionné après coup pour déployer.

| Perte 2021 tolérée vs TWIN (pts) | Poids TWIN (reste = fit récent) | BA 2020 attendue max | 2021 attendue | Totale attendue |
|---:|---:|---:|---:|---:|
| 0,00 | 100,00 % | 56,65 % | 55,70 % | 56,32 % |
| 0,25 | 87,37 % | 57,32 % | 55,45 % | 56,47 % |
| 0,50 | 74,75 % | 57,99 % | 55,20 % | 56,62 % |
| 1,00 | 49,49 % | 59,33 % | 54,70 % | 56,92 % |
| 2,00 | 0,00 % | 61,96 % | 53,72 % | 57,51 % |

**Pas de gain gratuit.** Sur cette famille de cinq experts, conserver le score 2021 exige 100 % TWIN (56,65 % en 2020 et 55,70 % en 2021). Un mélange fixe ne peut dépasser le meilleur score individuel par année, ni dépasser **57,51 % attendu au total**. Même tolérer un point de perte en 2021 n'atteint pas 60 % attendu en 2020. Ce n'est pas une borne pour un routeur qui saurait, avant la clôture, quand changer en fonction d'un signal indépendant ; c’est le témoin sans détecteur de régime.

Courbe calculée à partir des 366 et 365 dates appariées du monitor déjà exploité. Ce résultat explique la portée limitée du mélange constant, ne valide ni une politique adaptative ni une performance en production. Réserve fermée.
