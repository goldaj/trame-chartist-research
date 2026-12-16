# GRAM — Les trous rendent trompeuses les bornes par duel

Extension du [contrôle de précédence](../20261216_gram_precedence_cycles_rank_alias/REPORT.md). Les mots sources font neuf pas et ont trois A, trois B, trois C, mais le décodeur ne connaît pas ces effectifs finaux. Il n'observe que le mot masqué et l'emplacement des trous. Chaque trou peut donc contenir l’une des trois lettres.

| Comparaison | Un trou | Deux trous |
|---|---:|---:|
| Mots partiellement vus, après déduplication | 15 120 | 37 800 |
| Au moins un sens de cycle vraiment possible | 270 | 1 350 |
| Les trois intervalles suggèrent au moins un sens possible | 1 494 | 12 432 |
| Au moins un sens proposé impossible en réalité | 1 224 | 11 340 |
| Cycle certain du même sens pour toute complétion | 0 | 0 |
| Suppression naïve : cycles annoncés dont impossibles | 54 dont 24 | 216 dont 96 |

Contre-exemple généré : `?ABBBCCCA`. Avec A, B ou C au premier pas, les soldes `(AB,BC,CA)` sont respectivement **(3,9,−3)**, **(−2,12,0)**, **(0,6,2)**. Les trois maxima sont positifs, mais aucune même complétion n’obtient trois soldes positifs. Le raccourci par intervalles donne ici une possibilité inventée. En revanche, si les trois minima sont tous strictement positifs, toute complétion a bien un cycle du même sens ; le test a confirmé que cette règle de certitude est exacte pour ces diagnostics.

**Conséquence :** ne pas former un cycle à partir de trois maxima calculés séparément. Pour quelques trous, conserver les triplets possibles ensemble ; sinon dire « non résolu », en libellant distinctement les possibilités et les garanties. Le témoin qui supprime le trou annonce des cycles possibles ou futurs par accident et ne doit pas servir de valeur de remplacement. Aucune conclusion marché, aucun ajustement. [Protocole](PROTOCOL.md) · [Code](check.mjs) (`node check.mjs`) · [Agrégats](metrics.json).
