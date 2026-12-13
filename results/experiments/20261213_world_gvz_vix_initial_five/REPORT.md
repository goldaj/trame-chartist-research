# WORLD · Cinq clôtures GVZ/VIX ont un premier millésime ALFRED du même jour

Le [premier pilote](../20261210_world_gvz_vintage_three/REPORT.md) ne pouvait pas récupérer les CSV. Les formulaires officiels [GVZCLS](https://alfred.stlouisfed.org/series/downloaddata?seid=GVZCLS) et [VIXCLS](https://alfred.stlouisfed.org/series/downloaddata?seid=VIXCLS) ont effectivement livré deux petits ZIP après sélection du 16 au 20 mars 2020 pour les observations, et des sept millésimes disponibles du 16 au 24 mars, options Index / Observations, Initial Release Only / Zipped CSV. La tentative de 502 millésimes GVZ n'a pas produit de fichier dans le délai ; couverture 2020–21 complète toujours non vérifiée. Le petit extrait passe, donc ne pas conclure à l'indisponibilité des millésimes.

| Horloge ALFRED, observation → `realtime_start_date` | Lignes valides | Même jour civil | Décalage entre indices |
|---|---:|---:|---:|
| Clôture GVZ | 5 | 5 | — |
| Clôture VIX | 5 | 5 | — |
| Intersection avec max des deux millésimes | 5 | 5 | 0 cas |

CSV SHA-256 GVZ `c5b3843cea04a6ba3fd9eac1cf38b2e2944f25d5f4163a21db3e0428232febd3` ; VIX `d62978e9510d7897eda470b6727f47cd3f4e4db277973d6b8ee0917ff2345d61`. Vérifier série, valeur non vide, unicité des dates et joindre sur date d'observation ; prendre le maximum des deux dates `realtime_start_date`. Le [guide ALFRED](https://alfred.stlouisfed.org/help) décrit le repli possible vers la première disponibilité FRED ; `lag=0` signifie une date et **ne prouve ni le même instant de publication ni une heure de réception**. Attendre la fin du jour civil de la source, avec témoin d'une séance supplémentaire ; ne pas assimiler diffusion à heure de clôture. Les deux indices sont des volatilités implicites, pas un prix en or ou un rendement. Cinq séances d'un seul épisode, insuffisant pour un modèle ; obtenir un extrait d'un autre régime et élargir par lots bornés si utile.

Indices et données privées de travail non redistribués (voir droits [GVZ FRED](https://fred.stlouisfed.org/series/GVZCLS) et [VIX FRED](https://fred.stlouisfed.org/series/VIXCLS)). Aucun fit, prix ou score BTC, aucune observation 2022–26.
