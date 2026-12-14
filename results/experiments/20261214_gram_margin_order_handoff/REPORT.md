# GRAM : le meilleur score apparent n'est pas toujours une préférence certaine

Sur 216 triplets d'intervalles, 63 préférences certifiées contre 150 au tri par milieu. Exemple où les deux diffèrent : `[[-2,0],[-2,-2],null]`. 139 968 préfixes, permutation des identités vérifiée, 2 646 bascules possibles entre deux origines consécutives. Élargir un seul intervalle ne transforme pas un choix incertain en préférence certifiée différente. En absence de l'expert actif, on ne l'impute pas à zéro.

La référence de tri n’est pas une vérité : les intervalles devront être calibrés, à horizons et poids égaux, sur des dates antérieures. L’automate n’impose aucune attente entre deux décisions certifiées et ne crée pas de signal directionnel à lui seul. Aucun marché, aucune précision annoncée. [Protocole](PROTOCOL.md) · [Code](check.js) (`node check.js`).
