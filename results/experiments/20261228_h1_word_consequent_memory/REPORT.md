# Transfert H+1 de la mémoire du conséquent du mot

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/512653e9bac6ae4bbd6c1dd0a923d2c85cc04225/results/experiments/20261228_h1_word_consequent_memory/PROTOCOL.md). 20 évaluations, 14 336 contrôles oracle et préfixe, 16 empreintes natives BTC H1. TRAIN 8 691, deux DEV 1 395 heures, amorce fixée 68H et reset aux trous ; le support diffère d'une origine par période du pilote ancien de récurrence d'âge, donc ne pas prétendre avoir apparié ses scores. Toutes les comparaisons présentes sont appariées, aucun accès à la réserve.

| Fenêtre | LAST | WORD4 | CONSEQUENT | DISJOINT | ROT | MAJ3 | AGE-CONSEQUENT | WORD-AGE-CONSEQUENT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 54.879 % | 54.442 % | 54.879 % | 54.879 % | 54.879 % | 54.885 % | 54.879 % | 53.126 % |
| 2019NovDec | 56.858 % | 55.542 % | 56.858 % | 56.858 % | 56.858 % | 56.716 % | 56.858 % | 56.547 % |

Quasi-disponibilité de la mémoire : 1 394/1 395 occurrences de chaque fenêtre, 1 394/1 393 pour disjoint. Les conséquents diffèrent de disjoint sur 117/127 origines, de ROT sur 560/561 et de MAJ3 sur 356/362. **CONSEQUENT, DISJOINT, ROT-CONSEQUENT, AGE-CONSEQUENT et LAG-SIGN pourtant exactement LAST sur les 2 790 origines** (aucune bascule de décision, pas une identité universelle de modèle). MAJ3 ne change que deux décisions par fenêtre : 0/−2 correctes nettes face à LAST. WORD-AGE-CONSEQUENT 53,126/56,547 % vs 54,879/56,858, −23/−4 correctes nettes et bornes négatives. La combinaison des vrais labels précédemment observés avec l'âge et les mots ne résout pas la stagnation. À distinguer d'un réentraînement de modèle complet après chaque bougie, déjà testé dans d'autres expériences. [Agrégats](metrics.json), aucune promotion.
