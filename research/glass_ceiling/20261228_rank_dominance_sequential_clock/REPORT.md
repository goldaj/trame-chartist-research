# Horloge séquentielle de rang : probabilité exacte sous nul synthétique

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/7e47aa369ff19bed220e6cf911598c66c6965ff1/research/glass_ceiling/20261228_rank_dominance_sequential_clock/PROTOCOL.md). 510 mots ordonnés examinés, 92 160 énumérations indépendantes signe×permutation à longueur6 pour les deux règles. Masse des chemins et dates de première fermeture identiques aux calculs DP. Aucun prix lu, aucun fit.

| Seuil bilatéral conditionnel | Avant cap (n<8) | Premier seuil à n=8 | Au moins un seuil n≤8 | À lecture unique n=8 | Cap forcé sans seuil | Durée moyenne |
|---|---:|---:|---:|---:|---:|---:|
| 20 % | 20,6845 % | 4,1760 % | **24,8605 %** | 14,8438 % | 75,1395 % | 7,5015 |
| 10 % | 7,5893 % | 1,9531 % | **9,5424 %** | 6,2500 % | 90,4576 % | 7,8929 |

À n=8, dénominateur exact 8!×2^8 = 10 321 920 histoires équiprobables. 2 566 080 / 10 321 920 atteignent au moins une fois le seuil 20 %, contre 1 532 160 à lecture unique ; seuil10 %, 984 960 contre 645 120. Avant longueur 5 le seuil20 % ne peut pas être atteint avec deux signes présents au moins deux fois chacun ; seuil10 % pas avant longueur6. La discrétisation rend la règle conservatrice à certaines longueurs, mais la répétition des regards crée davantage de déclenchements que lecture unique, et pour 20 % dépasse le seuil nominal. Ce n'est pas un taux de faux signaux du Bitcoin.

## Méthode exacte

Pour mot ordonné par module et k hausses, U compte paires hausse>baisse : la somme des rangs des hausses moins k(k+1)/2. Le renversement remplace U par k(n−k)−U. On compte les mots binaires de rangs ayant k hausses et une valeur absolue de 2U−k(n−k) au moins égale à l'observée ; division par le nombre total de mots de k hausses. Les rangs d'insertion successifs sont uniformes et indépendants dans le modèle des modules IID continus ; chaque rang et signe ajoute 2n transitions à longueur n. Le compteur des préfixes encore ouverts n'enregistre qu'une première fermeture. Pour comparer à l'horizon 6, énumération indépendante de toutes les permutations des modules et mots de signes, rejet des préfixes fermés. Aucun arrondi ne décide du seuil.

La grammaire dynamique a donc un rythme intrinsèque même sans information. Pour la tester sur marché, conserver un témoin fixe à même longueur et un déclencheur à budget temporel comparable ; traiter les égalités, zéros et dépendance des modules explicitement. Les deux seuils sont des définitions de parseur, pas des seuils de certitude prédictive. Reproduction `node run.js`, V8 monothread <1 s observée. Pas de nouvelle expérience de marché ni de promotion ; réserve fermée.
