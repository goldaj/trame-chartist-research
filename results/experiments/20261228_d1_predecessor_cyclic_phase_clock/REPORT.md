# Horloge du mot antérieur : toutes les rotations

Préenregistrement `0606968d9e7050a4e4d9214d25e0b0c7356eea14`, 26 244 fixtures, 209 952 vérifications de préfixe, 581 durées exactement retardées. Les compteurs de chaque rotation sont actualisés avant la fermeture, sans réinterprétation du passé. 54 évaluations. PHASE0 reproduit les six résultats BA du précédent REPEAT exactement, témoin conservé. 

| DEV | LAST | AGE | LENGTH | EMIT | CYCLIC | PHASE0 | FIX4 | CLOCK-LAG | TOKEN-LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44.059 | 49.327 | 47.187 | 51.603 | 48.562 | 44.489 | 52.300 | 51.187 | 51.787 |
| 2016 | 53.068 | 48.489 | 48.022 | 49.368 | 45.870 | 52.308 | 49.918 | 46.355 | 49.231 |
| 2017 | 46.597 | 50.529 | 45.614 | 52.559 | 51.516 | 45.907 | 46.936 | 48.921 | 51.639 |
| 2018 | 55.632 | 48.896 | 53.781 | 48.390 | 48.401 | 51.257 | 49.555 | 47.995 | 48.474 |
| 2019 | 51.005 | 44.592 | 42.114 | 54.762 | 49.758 | 53.582 | 51.654 | 50.556 | 50.374 |
| 2020–21 | 57.362 | 51.821 | 51.117 | 49.174 | 50.372 | 55.281 | 52.714 | 51.984 | 49.799 |

Sur 2020/21, CYCLIC 116 fermetures, dont 93 déclenchées, vs PHASE0 178/170. Le contenu à durée identique retardé change l'état sur 330/731 jours. CYCLIC 50,372 % vs PHASE0 55,281 % et LAST 57,362 %, 41 bonnes décisions nettes perdues vs LAST, borne −9,962 pp. CLOCK-LAG 51,984 %, FIX4 52,714 %, TOKEN-LAG 49,799 %. En 2017 CYCLIC 51,516 % vs LAST 46,597 %, +40 nettes borne +0,165 pp, mais TOKEN-LAG 51,639 % (+41) : gain local n'atteste pas l'horloge elle-même. La flexibilité de phase prolonge mécaniquement des matches à référence fixée; les références divergent après chaque fermeture, il n'y a pas d'ordre global démontré entre nombres de segments. Dans JSON vsMAX/any_vs_max réfèrent PHASE0, pas mouvement dominant. Aucun résultat confirmatoire, pas de réajustement ni réserve. CSV historique Bitstamp préexistant, recherche non commerciale, agrégats seulement. Rejouer `node run.js prefix.csv`, lignes 1–3654, empreinte vérifiée.