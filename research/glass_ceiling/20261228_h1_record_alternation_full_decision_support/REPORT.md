# Support de décision complet des records alternés — H+1

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/fb3b0172795ba43b42be40540bb71045a4012dcd/research/glass_ceiling/20261228_h1_record_alternation_full_decision_support/PROTOCOL.md). TRAIN 2018 seulement, 8 740 origines, douze SHA (aucune lecture des quatre fichiers DEV), 32 805 fixtures de modes, 262 440 contrôles, 1 181 durées exactes. Calcul entier exact des signes de marge dans 298 cellules autorisées (enveloppes conservatrices quand signalé). LAST apprend l'inversion du signe récent.

| Bras | Cellules légales | Vues | Différentes de LAST | Vues différentes | Origines TRAIN affectées |
|---|---:|---:|---:|---:|---:|
| AGE | 16 | 16 | 0 | 0 | 0 |
| LENGTH | 12 | 12 | 1 | 1 | 138 |
| EMIT | 18 | 8 | 5 | 0 | 0 |
| TWO-SWITCH | 34 | 28 | 5 | 2 | 198 |
| ONE-SWITCH | 44 | 28 | 9 | 1 | 45 |
| UNIT-CLOCK | 42 | 18 | 14 | 2 | 60 |
| FIX4 | 14 | 8 | 6 | 3 | 332 |
| CLOCK-LAG | 84 | 50 | 30 | 13 | 268 |
| TOKEN-LAG | 34 | 28 | 4 | 1 | 100 |

**AGE = LAST sur tout l'alphabet nominal**, et EMIT = LAST sur les cellules vues (5 décisions potentiellement différentes uniquement sur cellules nominales non vues, dont certaines peuvent être impossibles). TWO-SWITCH diffère de LAST dans 5/34 cellules de l'enveloppe, dont 2/28 observées (198/8 740 origines TRAIN). Il existe donc une différence de décision susceptible de se manifester, mais on ne peut pas la transformer en preuve d'amélioration. **Le prior légal et nominal produisent exactement la même décision sur toutes les cellules autorisées, zéro égalité** pour ces neuf décodeurs figés. Ajouter des dates sans réentraînement ne peut pas créer d'écart directionnel entre ces deux lissages dans ces enveloppes ; cela n'exclut pas un effet de refit. Diagnostic TRAIN seul, pas une nouvelle évaluation de marché ni une conclusion confirmatoire. [Agrégats](metrics.json), aucune réserve.
