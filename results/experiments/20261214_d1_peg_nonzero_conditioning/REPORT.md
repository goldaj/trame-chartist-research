# J+1 : le signe neutre du stablecoin, séparé du contenu directionnel

355 jours complets en entraînement, 357/364 en 2021, repli TWIN ailleurs. Comparaison d'un résidu d'interaction (table jointe / produit des marges paire et stablecoin par classe), avec et sans pondération par la quantité d'heures actives, et à positions nulles identiques dans le témoin permuté. Heures actives médianes par jour : 19 en TRAIN, 17 en MONITOR.

| Bras | Précision équilibrée | Corrections / erreurs ajoutées | Brier | Borne à 5 % du gain (points) |
|---|---:|---:|---:|---:|
| TWIN | 55.838 % | 0 / 0 | 0.24999 | 0.00 |
| joint | 50.091 % | 66 / 85 | 0.26397 | -8.77 |
| neutral_only | 50.945 % | 49 / 65 | 0.25350 | -7.28 |
| nonzero_by_24 | 51.063 % | 27 / 44 | 0.25173 | -7.43 |
| nonzero_by_active | 50.453 % | 32 / 51 | 0.25222 | -8.52 |
| nonzero_shuffled | 53.555 % | 41 / 49 | 0.25055 | -6.62 |

Le modèle à nombre actif variable et son témoin permuté divergent sur 121 décisions. Aucune modification du bot, de la réserve ou des décisions historiques figées. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Métriques et empreintes](metrics.json).
