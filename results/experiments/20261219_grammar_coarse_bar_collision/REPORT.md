# À huit pas, deux bougies ordonnées sauvent le premier passage
[Protocole](PROTOCOL.md) · `node gate.js` · sorties identiques au second passage.

À six et sept pas, aucune collision parmi 729 et 2 187 trajectoires. À huit pas, les trajectoires `0,-1,-2,-1,0,1,2,1,0` et son opposée donnent le même OHLCV mais des premiers franchissements opposés.

| Représentation à huit pas | Groupes | Ambigus | Trajectoires non identifiables |
|---|---:|---:|---:|
| OHLCV entier | 95 | 1 | 2/6 561 |
| Entier + préfixe ordonné | 1334 | 0 | 0 |
| Deux OHLCV ordonnés | 484 | 0 | 0 |
| Mêmes OHLCV, ordre effacé | 469 | 1 | 2/6 561 |

Les deux sous-bougies conservent le premier franchissement avec un résumé plus compact sur cette grille. L'ordre est la différence avec le témoin. Une bougie réelle peut contenir un nombre variable de pas et des sauts ; ce résultat ne borne ni la fréquence réelle des ambiguïtés ni le score H+1. À partir d'OHLC seulement, un premier passage ambigu doit rester inconnu au lieu d'imputer un ordre. Aucun prix ni réserve.
