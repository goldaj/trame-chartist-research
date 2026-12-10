# GRAM — deux circuits peuvent se suivre, s’emboîter ou s’entrelacer

Chaque intervalle va du premier passage d'une paire d'états à son premier retour inverse. On ne réécrit pas ces dates. Sur **262 144** mots artificiels de neuf symboles, 18 552 ferment deux circuits disjoints :

| Ordre des intervalles | Mots qui ferment | Première longueur possible | Retards réels par rapport à la règle libre |
|---|---:|---:|---:|
| Successifs | 15 240 | 6 | 24 |
| Emboîtés | 2 976 | 7 | 24 |
| Entrelacés | 384 | 8 | 0 |

Les familles ne sont pas exclusives sur toute une fenêtre : deux paires disjointes différentes peuvent fermer à des instants successifs. Exemple entrelacé : `0,1,2,3,1,0,3,2`, où les paires 0↔1 et 2↔3 ouvrent aux positions 2 et 4 et ferment aux positions 6 et 8. Sur cette fixture courte, l'entrelacement **filtre des fenêtres**, sans apporter un nouvel instant parmi celles retenues. Il faut donc imposer un témoin apparié en durée avant d'attribuer un résultat à l'ordre des intervalles.

39 996 vérifications de préfixe, deux exécutions identiques ; `node research/trame_parallel/gram_circuit_intervals.js`. Aucun prix ou score BTC.
