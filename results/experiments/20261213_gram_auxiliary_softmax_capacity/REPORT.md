# GRAM — prédire quatre sous-classes change le modèle sans ajouter de donnée

[Protocole avant calcul](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json) · [Test J+1 de la stabilité auxiliaire](../20261213_d1_close_stability_auxiliary/REPORT.md)

Fixture de quatre coins : deux signes d'entrée identiques donnent la classe positive. Sur **343** séparateurs affines entiers, le meilleur donne **3/4**. Pour tout séparateur affine, la somme des scores sur les deux coins positifs est égale à la somme sur les deux coins négatifs (deux fois l'intercept) : impossible de séparer parfaitement les classes.

Une tête à quatre logits linéaires ±(x+z) pour les sous-classes positives et ±(x−z) pour les négatives donne **4/4** après agrégation. Le score de direction compare deux sommes d'exponentielles : la frontière n'est plus affine. Doubler simplement les deux logits d'une tête binaire donne toujours **3/4**, car les poids liés rétablissent la même frontière.

**Conclusion expérimentale, pas commerciale :** couper l'étiquette en sous-classes peut améliorer un modèle via sa capacité, même sans champ d'entrée nouveau. Comparer à une tête binaire aide à décrire le changement, mais pour attribuer un gain au label auxiliaire il faut aussi un témoin **avec quatre logits libres**, et des sous-classes permutées sans changer la direction, les effectifs et les contraintes de TRAIN. Une permutation qui ne fait que renommer les sous-classes serait un témoin nul. Ici aucun prix, ajustement marché ni accès réserve. Deux replays exacts.