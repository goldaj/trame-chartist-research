# Mutualisation de formes de bougie par miroir · J+1

[Protocole](PROTOCOL.md) · [Code](run.js) · [Métriques](metrics.json), commit préalable `34a70d554ea7420114e044017b37f424ded86fb7`. 60 évaluations sur six fenêtres historiques, deux sorties identiques, six références LAST reproduites exactement.

525 bougies et clôtures précédentes de la grille synthétique 0–4 : inversion de tous les signes et code miroir 26−code confirmés ; tous les 27 codes sont réalisables. Une telle symétrie géométrique ne prouve pas une symétrie de marché. 26 labels nuls dans TRAIN récent, zéro dans TEST récent ; chacun a le même poids total 2 que les augmentations symétriques, mais reste de classe non-hausse. Pas de nouvelle observation indépendante.

| TEST | Origines | LAST | TERNARY | BODY | WICK | JOINT | MIRROR-LAST | MIRROR-BODY | MIRROR-WICK | MIRROR-JOINT | DUP |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 44,059 | 43,760 | 43,760 | 46,920 | 47,202 | 44,059 | 44,059 | 43,760 | 43,760 | 47,202 |
| 2016 | 366 | 53,068 | 50,000 | 52,592 | 46,575 | 46,575 | 46,932 | 49,524 | 46,896 | 51,630 | 46,575 |
| 2017 | 365 | 46,597 | 46,597 | 47,042 | 46,597 | 47,042 | 46,597 | 46,827 | 52,236 | 52,236 | 47,042 |
| 2018 | 365 | 44,368 | 44,368 | 50,000 | 47,985 | 47,985 | 44,368 | 44,368 | 50,276 | 50,276 | 47,985 |
| 2019 | 365 | 51,005 | 51,005 | 51,005 | 51,005 | 51,005 | 51,005 | 51,005 | 44,110 | 44,110 | 51,005 |
| 2020–21 | 731 | 57,362 | 57,362 | 57,362 | 51,256 | 57,362 | 57,362 | 57,488 | 56,106 | 56,106 | 57,362 |

En 2017 MIRROR-JOINT obtient 52,236 % contre LAST 46,597 %, avec 90 réparations et 59 dommages, borne descriptive +1,452 pp, contre JOINT et DUP +0,937 pp ; le résultat n'est pas réductible au doublement du poids TRAIN. Mais en 2019, MIRROR-JOINT 44,110 % contre 51,005 % ; 2020–21 56,106 % contre 57,362 %, 41/59 et borne −3,307 pp. Le témoin DUP reproduit JOINT pour les six résultats BA ; égalité BA ne garantit pas égalité des probabilités. MIRROR-BODY récent 57,488 % répare une seule décision, borne 0. MIRROR-WICK récent améliore sa propre ablation WICK (borne +0,889 pp) mais reste sous LAST. Aucune promotion ni retuning : symétrie utile localement, pas de transport. Les métriques absolues historiques ne sont pas un test indépendant ; CUT/TWIN non appariés, réserve fermée.
