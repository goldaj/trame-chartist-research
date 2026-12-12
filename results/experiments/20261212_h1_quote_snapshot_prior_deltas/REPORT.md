# H+1 — le traitement de deux deltas antérieurs au snapshot change le carnet reconstruit

Trois tranches Bitstamp d’une minute et extension 2021 à cinq minutes. Le témoin ajoute au snapshot généré les mises à jour reçues avant lui ; la référence démarre au snapshot. On n’a pas de preuve de la séquence réelle amont : **ce sont deux reconstructions diagnostiques**, pas une certification du carnet.

| Session | Points valides dans les deux bras | Meilleur bid/ask différent | Profondeur top 5 différente | Signe du déséquilibre différent |
|---|---:|---:|---:|---:|
| 2019, 1 min | 12/12 | 0 | 0 | 0 |
| 2020, 1 min | 12/12 | 0 | 0 | 0 |
| 2021, 5 min | 18/60 | 13 | 18 | 2 |

Dans le lot 2021, la minute initiale coïncide exactement avec le préfixe du lot de cinq minutes, et n'est pas additionnée. Deux mises à jour arrivent avant le snapshot ; la différence s’observe jusqu’à **110 s au dernier point comparable**, après quoi les points ne permettent pas de conclure à une convergence. Le témoin démarrant du vide renvoie un top 5 d’apparence valide sur tous les points, ce qui n’en garantit pas la fidélité : des ordres inchangés manquent par construction. Il faut donc exiger un état initial et ne pas certifier un jeton de profondeur par le seul aspect plausible du carnet.

Protocole avant relecture `cd94343`, code `5e4380e`, archives épinglées, restriction stricte à l'horloge de réception et suppression du futur vérifiées, deux relectures CPU identiques. [Agrégats](metrics.json) · [Code](check.py). Aucun réseau, fit ni score BTC, réserve fermée.