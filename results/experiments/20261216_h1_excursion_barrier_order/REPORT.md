# H+1 · L’ordre de franchissement des barrières ne change aucune direction

| Précision directionnelle équilibrée (8 760 heures par année) | 2020 | 2021 |
|---|---:|---:|
| CUT local | 56,830 % | 53,807 % |
| Barrières touchées, sans ordre, réappris | 56,629 % | 53,573 % |
| Premier ordre réel, réappris | 56,629 % | 53,573 % |
| Bougies parcourues à l’envers, réappris | 56,629 % | 53,573 % |
| Premier ordre réel, figé | 56,708 % | 53,563 % |

Les deux barrières sont touchées **197 fois (2,25 %) et 149 fois (1,70 %)**. Le témoin inverse change l’ordre de tous ces motifs. Pourtant, il y a **zéro direction différente** entre l’ordre réel réappris, le témoin inversé et le même modèle sans ordre. Par rapport à CUT, chacun de ces bras corrige 35/24 décisions et en dégrade 51/44 ; le delta apparié en 2021 est de −0,234 point, IC mensuel de −0,415 à −0,053 point. Le Brier change de moins de 0,000001 quand l’ordre est ajouté au compteur sans ordre. Figer ou réapprendre l’ordre ne procure pas non plus de gain contre CUT.

Conclusion locale : une signature qui restitue l’ordre dans les chemins fictifs peut distinguer quelques centaines de tokens réels sans faire franchir le seuil de décision. La rareté de ce motif et le poids des états ne permettent pas de conclure sur d’autres barrières, mais rien ne justifie de promouvoir ce réglage. Mutation des réponses à partir de 2021 et contrôle de l’horloge réussis. Pas d’accès à la réserve.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Chiffres](results.json) · [Chargeur](../20261216_d1_token_cross_scale/frozen_loader.py), commande depuis les entrées épinglées : `PYTHONPATH=. python check.py frozen_loader.py`.
