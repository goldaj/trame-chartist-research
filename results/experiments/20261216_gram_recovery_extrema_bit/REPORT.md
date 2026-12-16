# GRAM · Le sens du premier pas distingue mieux les coupes que l’ordre des extrêmes

| Observation (15 625 parcours synthétiques) | Existence indécidable | Coupe certaine et datée | Absence certaine |
|---|---:|---:|---:|
| OHLC seul | 11 374 | 41 | 901 |
| OHLC + ordre des premières atteintes des extrêmes | 10 944 | 68 | 913 |
| OHLC + milieu au-dessus de l’ouverture | 11 369 | 46 | 906 |
| OHLC + premier incrément strictement positif | **10 569** | **79** | **1 289** |

À un bit de stockage identique, le premier incrément lève **805** ambiguïtés d’existence, contre **430** pour l’ordre des extrêmes et **5** pour le milieu. Le signe du premier incrément aide surtout quand la clôture est en hausse : 692 incertitudes levées dans ce groupe, contre 113 lorsque la clôture n’est pas en hausse. Cela ne rend pas la date identifiable dans la plupart des cas : 79 sur 15 625. L’ordre des extrêmes laisse légèrement plus de **coupes dont l’existence est certaine mais pas la date** (3 700 vs 3 688), d’où l’intérêt de conserver le décompte séparément.

Ce gain tient au langage « recul puis retour » sur un catalogue exhaustif à pas bornés ; il ne prouve ni que la première minute d’une vraie bougie suffit, ni qu’elle prédit la direction suivante. Les bits ne coûtent pas la même chose à observer : l’ordre des extrêmes requiert le trajet fin ; le premier signe requiert seulement le premier pas réellement observé. Ne jamais le reconstituer à partir d’OHLC. Les découpages testés ne sont comparables qu’en stockage, pas en coût de collecte.

[Protocole](PROTOCOL.md) · [Code](check.js) (`node check.js`) · [Comptes](results.json).
