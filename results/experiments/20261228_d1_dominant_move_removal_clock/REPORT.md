# Frontière de fragilité au mouvement dominant — J+1

**Verdict : découpage dynamique effectif, pas de gain transportable.** 54 évaluations, 62 500 fixtures mode×mot, 375 000 vérifications de préfixe et réflexion, JS 14097 ms. [Protocole](PROTOCOL.md) gelé dans `2513d78782c2fd3b551472ec606d1fd4006314bd`, [code](run.js), [agrégats](metrics.json).

| DEV | LAST | AGE | LENGTH | EMIT | JOINT | FIXED | LAST-REMOVE | UNIT | LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44.059 | 50.520 | 50.335 | 53.578 | 45.301 | 50.868 | 53.166 | 50.502 | 47.579 |
| 2016 | 53.068 | 48.782 | 52.134 | 54.716 | 53.095 | 51.108 | 51.053 | 53.187 | 56.364 |
| 2017 | 46.597 | 51.112 | 47.179 | 49.268 | 48.286 | 47.106 | 51.132 | 49.243 | 52.049 |
| 2018 | 55.632 | 52.802 | 49.429 | 54.146 | 55.026 | 53.966 | 52.775 | 53.338 | 52.702 |
| 2019 | 51.005 | 56.903 | 52.702 | 52.880 | 52.930 | 52.735 | 53.650 | 55.611 | 53.113 |
| 2020–21 | 57.362 | 51.338 | 56.204 | 52.965 | 53.143 | 52.186 | 49.787 | 53.007 | 54.525 |

BA en %, supports communs. L'amorce 10 produit une orientation LAST différente en 2018 de celle du lot à amorce 17 ; ne pas comparer sans appariement.

- Sur 731 jours récents, MAX 212 fermetures (186 déclenchées), FIXED182, LAST-REMOVE139 (83 déclenchées), UNIT91 (0 déclenchée). JOINT≠FIXED721, LAST-REMOVE568, UNIT666, LAG167. Les comptages sont différences des compteurs aux bornes, première origine exclue.
- UNIT ne peut déclencher une inversion stricte : somme entière, retrait d'une lettre dans {-1,0,1} ne peut passer directement d'un signe non nul à l'autre. Il est donc un témoin au plafond8, pas un témoin de même durée. FIXED et LAST-REMOVE restent distincts.
- JOINT53,143 % vs LAST57,362 %, −41 correctes nettes et borne −6,959 pp. LENGTH56,204 proche mais −10 nettes, borne −3,847. 2019 AGE56,903 contre51,005, borne négative; en récent AGE51,338. Pas de transport. Contrôle de préfixe synthétique valide la règle, ne prouve pas prédictibilité ni indépendance. TWIN non apparié, réserve fermée, aucune promotion.
