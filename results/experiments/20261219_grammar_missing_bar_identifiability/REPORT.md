# Un trou ne vaut pas une minute immobile
[Protocole](PROTOCOL.md) · `node gate.js`, deux sorties égales. Huit pas bornés, 6 561 trajectoires, seuil ±2. Pour chaque trajet, l’ensemble compatible conserve la vérité et ne déclare certains que les premiers passages communs à ses complétions.

| Positions masquées | Mauvais tokens si on reporte la valeur précédente | Trajectoires ambiguës avec le masque seul | Ambiguïtés avec extrêmes indépendants |
|---|---:|---:|---:|
| 2 | 192 | 576 | 0 |
| 2, 3 | 402 | 1642 | 0 |
| 2, 3, 4 | 662 | 2667 | 0 |

Dans ce petit univers, les extrêmes indépendants suffisent à lever les ambiguïtés aux trois masques fixés. Il ne faut pas généraliser à une bougie avec sauts ou masque qui cache les deux passages : même des extrêmes exacts peuvent alors ne pas suffire. Le report de prix invente un ordre sur des cas dont le signal n’est pas observé ; garder un token « inconnu » ou du contexte indépendant est préférable à présenter cette imputation comme une observation. Ce ne sont ni minutes réelles, ni fréquences de marché ni prévisions. Réserve fermée.
