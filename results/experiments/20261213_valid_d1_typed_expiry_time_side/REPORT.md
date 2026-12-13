# VALID · À J+1, 104 des 117 divergences typées ne changent que l’heure

Le rejeu reproduit **716 dates communes** et **117 divergences** sur le marché, dont 58 erreurs TWIN. Sur l'ensemble des 731 dates 2020–21, TWIN est à **56,317 %**.

| Différence strict vs uniforme | Cas | Erreurs TWIN | Plafond si tout est corrigé sans dégâts |
|---|---:|---:|---:|
| Fermeture présente d’un seul côté du comparatif | 9 | 6 | 57,120 % |
| Heure différente, même côté | 104 | 50 | 63,162 % |
| Même heure, côté différent | 1 | 0 | 56,317 % |
| Heure et côté différents | 3 | 2 | 56,617 % |

Les différences **de côté seules à heure identique** ne donnent aucune erreur réparable dans ce lot. Même en acceptant des heures différentes, les quatre différences de côté ne rendent que **deux** erreurs accessibles, plafond **56,617 %**. Le [plafond global de 64,265 %](../20261213_d1_typed_expiry_venue_first_support/REPORT.md) ne dit donc rien de favorable sur un sélecteur qui utiliserait le côté. Le témoin à place unique retardée retrouve la même structure dominante : **54/55** divergences ne changent que l'heure, aucune ne change le côté lorsqu'il y a deux fermetures.

Le test utile compare maintenant deux politiques à **horaire de fermeture apparié** et une lecture des impulsions brutes, ou isole le temps de fermeture comme un signal hypothétique en soi. Il ne faut pas attribuer à la géométrie ce qu'un simple changement d'horloge explique. Rejeu avec trois fixtures UTC, mêmes absences et références, aucun ajustement ni accès à la réserve. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
