# Contraste volume signé et masse plate, H+1

Préenregistré avant calcul, 16 SHA, 4215 TRAIN, 4416 inutilisées, 45864 contrôles synthétiques et 364 préfixes. Deux replays identiques SHA-256 03392af8a00f8c02124965d41bcf8d5ea24d62b210817b3d7b84de07be64683e. Comparaison avec la même définition que J1 où aucune fenêtre TEST n'avait de masse plate positive.

## 2019AugSep, 1335 origines

TRAIN fenêtres avec masse plate positive 16/4215 ; TEST 8/1335 (5 non-hausses, 3 hausses). Changements du token par rotation conditionnelle 803, globale 809. Les deux rotations diffèrent sur 8 tokens et 2 décisions. Les fenêtres chevauchantes ne sont pas des événements indépendants.

| Bras | BA % | R/D vs LAST | borne vs LAST pp | borne vs COUNT | borne vs PRICE | borne vs FLAT | borne vs COND-ROT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 54.954 | 0/0 | 0.000 | -0.632 | 0.027 | 2.981 | 0.000 |
| COUNT | 55.268 | 4/0 | 0.078 | 0.000 | 0.362 | 3.382 | 0.081 |
| PRICE | 52.472 | 252/287 | -5.095 | -5.320 | 0.000 | 0.428 | -5.008 |
| VOLUME | 51.878 | 247/300 | -5.924 | -6.161 | -2.681 | 0.050 | -5.850 |
| FLAT | 49.878 | 331/366 | -7.294 | -7.542 | -4.726 | 0.000 | -7.181 |
| CONTRAST | 50.937 | 310/362 | -7.194 | -7.423 | -4.518 | -1.255 | -7.154 |
| CONTRAST-FLAT | 50.886 | 308/361 | -7.309 | -7.525 | -4.558 | -1.328 | -7.195 |
| LAST-CONTRAST | 54.954 | 0/0 | 0.000 | -0.632 | 0.027 | 2.981 | 0.000 |
| LAST-CONTRAST-FLAT | 54.889 | 1/2 | -0.194 | -0.717 | -0.023 | 2.885 | 0.000 |
| COND-ROT | 54.889 | 1/2 | -0.194 | -0.717 | -0.023 | 2.885 | 0.000 |
| GLOBAL-ROT | 54.882 | 2/3 | -0.216 | -0.717 | -0.025 | 2.885 | -0.035 |

Oracle union 97.720 %, non prédictif.

## 2019NovDec, 1335 origines

TRAIN fenêtres avec masse plate positive 16/4215 ; TEST 8/1335 (3 non-hausses, 5 hausses). Changements du token par rotation conditionnelle 809, globale 809. Les deux rotations diffèrent sur 2 tokens et 1 décisions. Les fenêtres chevauchantes ne sont pas des événements indépendants.

| Bras | BA % | R/D vs LAST | borne vs LAST pp | borne vs COUNT | borne vs PRICE | borne vs FLAT | borne vs COND-ROT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 57.019 | 0/0 | 0.000 | -0.157 | -0.592 | 4.538 | 0.000 |
| COUNT | 57.022 | 1/1 | -0.149 | 0.000 | -0.554 | 4.603 | -0.076 |
| PRICE | 54.996 | 272/300 | -4.386 | -4.388 | 0.000 | 3.030 | -4.113 |
| VOLUME | 53.069 | 259/317 | -6.679 | -6.682 | -3.833 | 1.095 | -6.470 |
| FLAT | 50.160 | 299/379 | -8.958 | -8.947 | -6.711 | 0.000 | -8.759 |
| CONTRAST | 49.648 | 277/375 | -9.975 | -9.966 | -7.648 | -2.656 | -9.603 |
| CONTRAST-FLAT | 49.648 | 278/376 | -9.966 | -9.964 | -7.638 | -2.646 | -9.659 |
| LAST-CONTRAST | 57.019 | 0/0 | 0.000 | -0.157 | -0.592 | 4.538 | 0.000 |
| LAST-CONTRAST-FLAT | 56.646 | 1/6 | -1.043 | -1.047 | -0.823 | 4.233 | -0.228 |
| COND-ROT | 56.722 | 1/5 | -0.813 | -0.819 | -0.776 | 4.309 | 0.000 |
| GLOBAL-ROT | 56.796 | 1/4 | -0.596 | -0.665 | -0.740 | 4.382 | 0.000 |

Oracle union 96.799 %, non prédictif.

## Conclusion

Le support absent à J1 existe à H1 mais reste trop rare (16/4215 en TRAIN, 8/1335 dans chaque TEST, soit environ 0,38 % et 0,60 % des fenêtres). Le contraste combiné à LAST donne exactement LAST dans les deux fenêtres. L'ajout de la masse plate change 3 puis 7 décisions (1R2D, 1R6D) ; la rotation conditionnelle change le même nombre ou une de moins et n'est pas dépassée de manière robuste. Les deux rotations n'ont que 2 puis 1 décisions différentes. La masse plate n'a pas assez de support pour attribuer un gain à ce couplage, même si les identités sont valides. COUNT améliore la première fenêtre de quatre erreurs nettes, borne +0,078 pp, pas la seconde ; aucun bras promu. Ne pas traiter des replays chevauchants ou l'oracle élevé comme un gain. Suite : comparer la même structure sur des créneaux plus fins disponibles et autorisés, d'abord en audit de support, ou passer aux chaînes ternaires d'ordre joint. Réserve 2022–26 fermée.
