# GRAM · Le rayon sur trois rangs laisse toutes les coupes ex æquo dans 85,4 % des mots

Sur un alphabet 0,1,2, si le plus grand écart minimal des deux segments vaut 2, **toutes les coupes** minimisent ce critère et aucun conflit n’est possible ; s’il vaut 0, la même coupe annule les écarts aux médianes. Le seul cas restant sépare toutes les occurrences de 0 des occurrences de 2 : toute coupe du côté rayon est alors dans l’intervalle entre le dernier extrême de gauche et le premier extrême de droite. Dans `000110112`, seule la coupe 6 sépare ces extrêmes, tandis que seule la coupe 3 minimise le coût médian.

Vérifié sur 85 293 mots artificiels : 72 874 platitudes (85,4 %) et 280 conflits à la longueur **terminale**. Le [premier essai](../20261210_gram_l1_linf_splits/REPORT.md) comptait 352 mots avec au moins un conflit sur **n’importe quel préfixe**, pas exclusivement au dernier. Quatre classes ou des amplitudes relatives doivent donc être comparées au simple effet de casser les égalités, sans supposer un signal plus fort.

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/gram_loss_split_extremes.js) · [Métriques](metrics.json). Deux exécutions identiques, aucun marché ni ajustement.
