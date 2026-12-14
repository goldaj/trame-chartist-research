# J+1 · Le volume prébudgété ne bat pas TWIN

Sur les **365 jours 2021**, la course de volume ferme **287** journées, contre 365 pour le quota de six heures du même signe et 289 pour le volume décalé à signes inchangés. **332 dates** diffèrent du quota par la fermeture, sa date ou son signe, dont **61** signes franchement opposés. L'oracle de ce masque très large, 149 erreurs touchées, plafonne à 96,416 % sur ce lot : c'est seulement une mesure de couverture, pas une prévision.

| Variante | Équilibrée | Brier | Réparées / ajoutées |
|---|---:|---:|---:|
| TWIN | 55,698 % | 0,249911 | — |
| Volume au budget fixé à midi | 53,799 % | 0,249635 | 24 / 31 |
| Quota de six heures | 51,846 % | 0,252288 | 36 / 50 |
| Volume tourné | 52,916 % | 0,249872 | 7 / 17 |

Le volume exact fait mieux que les témoins, tous sous TWIN. Intervalle exploratoire de la différence appariée contre TWIN **[−6,215 ; +1,710] points** sur mois UTC. Une petite baisse Brier ne valide pas de gain directionnel. La fréquence très différente des fermetures empêche d'attribuer l'écart de score exclusivement au volume : pour une comparaison de forme, égaliser le support temporel ou isoler les décisions de signe. Le signe du dernier prix n'est pas le côté initiateur d'une transaction.

TRAIN 364 dates 2020, trois fixtures UTC passées, TWIN conservé hors fermeture, aucune réserve ni donnée par date publiée. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
