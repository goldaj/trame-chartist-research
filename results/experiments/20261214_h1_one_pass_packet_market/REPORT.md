# H+1 · Un dépassement ouvre 457 fenêtres, sans gain aux décisions

Les paquets M1 [à annulation partiellement ordonnée](../20261214_gram_one_pass_packet_cancellation/REPORT.md) sont typés avec une médiane unique issue des **8 758 origines TRAIN 2020**. Sur les **8 760 heures 2021**, 3 461 fenêtres ferment avec la pile stricte, 3 918 avec un dépassement et 4 005 avec le simple inventaire. Le dépassement apporte **457 nouvelles fermetures**, aucune avancée d'une fermeture autrement atteinte. Ces 457 heures couvrent **213 erreurs CUT** ; un choix parfait les valorisant toutes plafonnerait à **56,242 %**, sans pouvoir atteindre 60 % dans ce lot. Ce plafond n'est pas un score prédictif.

| Variante | Équilibrée | Brier | Réparées / ajoutées |
|---|---:|---:|---:|
| CUT | 53,807 % | 0,24822047 | — |
| Pile stricte | 53,807 % | 0,24821737 | 1 / 1 |
| Un dépassement | 53,796 % | 0,24821225 | 1 / 2 |
| Inventaire | 53,774 % | 0,24820728 | 2 / 5 |

Le dépassement n'améliore pas les décisions ; l'écart contre CUT a un intervalle exploratoire de **[−0,046 ; +0,023] point**. La petite baisse du Brier n'augmente pas avec l'ordre : le témoin d'inventaire fait légèrement mieux en Brier, sans preuve de gain fiable. Cette pente expérimentale est strictement nulle hors fermeture ; le rejeu compare exactement les probabilités ouvertes au repère. Pas de nouveau réglage, archive hors réserve, aucun prix ou résultat par date publié. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
