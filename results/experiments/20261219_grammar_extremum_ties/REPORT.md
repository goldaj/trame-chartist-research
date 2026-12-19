# Les revisites des extrêmes changent l’ordre apparent

[Protocole](PROTOCOL.md) · [Code](replay.js). Deux rejeux `node replay.js` identiques, invariants vérifiés pour chaque chemin non plat.

| Pas | Chemins | Ordres premier/dernier opposés | Token entrelacé | Groupes de même durée/somme/enveloppe ambigus |
|---|---:|---:|---:|---:|
| 4 | 80 | 16 (20 %) | 24 | 1/21 |
| 6 | 728 | 126 (17,31 %) | 180 | 5/49 |

Le token entrelacé ne correspond pas seulement aux changements de signe : une revisite d’un extrême entre deux atteintes de l’autre peut donner le même ordre de premières et de dernières atteintes sans que les deux extrêmes soient séparés. Si un test de marché suit, conserver le token entrelacé plutôt que choisir silencieusement le premier ou le dernier extrême ; opposer le candidat à la même enveloppe et durée, et mesurer la direction sur une cible séparée. Aucun prix, aucune prévision, aucune promotion et aucune ouverture de la réserve.
