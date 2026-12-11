# VALID · Les réinitialisations changent le témoin d’imbrication

Sur **65 536** mots, garder la règle de réinitialisation de la deuxième ouverture mais ne plus contrôler l’identité à la fermeture donne **9 048** mots fermés contre **2 198** au parseur primaire. **14** ferment seulement au primaire et **12** changent de première frontière quand les deux ferment. Ainsi, supprimer le contrôle de type ne conserve pas exactement la trajectoire, même à politique explicite de réouverture identique.

Inversement, garder la fermeture typée mais autoriser de rouvrir le même canal donne **1 922**, dont **306** exclusifs de ce bras et **582** exclusifs du primaire. Le témoin sans types initial (16 384) changeait trois mécanismes. Pour un futur essai de direction, séparer explicitement **la frontière calculée une fois puis le type masqué** (contenu à frontière fixe) des **parseurs recalculés** (mécanisme), et ne pas assimiler l’un à l’autre.

Deux lectures identiques avec le même JavaScript ; reproductible par `node research/trame_parallel/valid_nested_typed_factorial.js`. Aucun ajustement ni accès à la réserve. [Protocole](PROTOCOL.md) · [Métriques](metrics.json).