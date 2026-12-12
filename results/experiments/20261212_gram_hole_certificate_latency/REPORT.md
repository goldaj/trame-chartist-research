# Une fermeture certaine n'est pas forcément datable, même en attendant

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). Rejeu des 16 384 mots de [la fixture des données manquantes](../20261212_gram_hole_state_barrier/REPORT.md). Les émissions restent stables à chaque extension du préfixe, sans révision des observations manquantes.

| Limite d'attente | Fermeture certaine E0 | Fermeture et signe certains E1 | Fermeture, signe et date certains E2 |
|---|---:|---:|---:|
| 3 pas | 3 072 | 3 072 | 3 072 |
| 5 pas | 4 704 | 4 608 | 4 096 |
| 7 pas | 5 958 | 5 460 | 4 468 |

Chaque E1 survient au même pas qu'E0 lorsqu'il existe : **une fois toutes les trajectoires sorties, leurs dates et signes sont absorbants**, et de nouvelles observations après la fermeture ne révèlent plus le signe manquant. Les 498 fermetures non signées à sept pas ne deviendront pas signées par simple prolongation, tant que les données manquantes ne sont pas résolues. Sur 992 émissions E1 à date ambiguë, la décision arrive après le premier passage plausible, avec **2,81 pas de différence en moyenne** ; elle coïncide toujours avec le dernier passage plausible dans cette fixture. Antidater au premier passage possible créerait donc un faux signal précoce.

Un parseur de marché peut émettre « fermeture certaine, signe inconnu » ou « signe certain, date dans une plage », plutôt que retarder indéfiniment en espérant lever une ambiguïté absorbante. Garder l'origine réelle de l'émission et ne pas assimiler cette certitude à un score de prévision. Rejeu `python check.py`, uniquement des données synthétiques, aucune réserve.