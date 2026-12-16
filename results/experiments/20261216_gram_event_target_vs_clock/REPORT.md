# GRAM — Deviner le signe du prochain événement ne revient pas à deviner le prochain pas
Énumération de **4 096** chemins synthétiques ; l'origine est la première fermeture du parseur. Pour un budget adaptatif, **3 744** chemins ont assez de pas pour observer aussi le deuxième événement (352 restent ouverts). Même si le signe de cet événement était parfaitement connu et réutilisé sans changement, le signe à un pas ne serait correct que **71,26 %** du temps sur cette intersection. Avec budget fixe, on obtient **63,11 %** sur son intersection de 3 904 cas. Zéro est conservé comme distinct et l'événement peut être plat (272 cas adaptatifs, 608 fixes).

Dans les **1 008** cas adaptatifs où l'événement finit au pas suivant, les signes coïncident toujours, par définition. On ne sait pas d'avance quels cas vont se fermer à ce pas. Sur les **2 736** autres qui se ferment plus tard, l'accord retombe à **60,67 %**. Ces proportions ne comparent pas deux prévisions de marché et n'évaluent pas une règle d'abstention.

Pour TRAME : un token peut être émis quand la courbe bouge assez, mais il faut noter à part sa durée et continuer à prédire la même cible H+1 ou J+1 aux mêmes instants. Ne pas annoncer une amélioration à horizon fixe en remplaçant silencieusement le prochain pas par le prochain événement. Aucune réserve ni aucun prix utilisé.

[Protocole avant calcul](PROTOCOL.md) · [Code](check.js) · [Décomptes](results.json).
