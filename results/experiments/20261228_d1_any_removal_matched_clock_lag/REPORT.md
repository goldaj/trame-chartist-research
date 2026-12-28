# ANY et horloge retardée à durées identiques — J+1

**Verdict : un véritable témoin de durée appariée, mais aucun gain transportable.** 54 évaluations, 62500 fixtures, 375000 vérifications de préfixe/réflexion, 991 événements réels appariés exactement dans le flux (hors bords), JS 12247 ms. [Protocole](PROTOCOL.md) gelé dans `342507144a3eb3f65ffb306b89e521e6025cfcb8`, [code](run.js), [agrégats](metrics.json). Les six scores MAX reproduisent le lot antérieur.

| DEV | LAST | AGE | LENGTH | EMIT | ANY | MAX | FIX4 | CLOCK-LAG | TOKEN-LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44.059 | 49.440 | 52.648 | 53.079 | 46.349 | 45.301 | 52.515 | 52.200 | 50.089 |
| 2016 | 53.068 | 49.780 | 50.897 | 54.643 | 53.590 | 53.095 | 50.769 | 55.101 | 51.758 |
| 2017 | 46.597 | 47.427 | 45.460 | 51.633 | 48.547 | 48.286 | 47.196 | 50.252 | 52.156 |
| 2018 | 55.632 | 48.163 | 49.513 | 53.825 | 51.964 | 55.026 | 48.560 | 51.916 | 49.396 |
| 2019 | 51.005 | 50.840 | 55.227 | 51.136 | 51.402 | 52.930 | 51.339 | 53.645 | 53.480 |
| 2020–21 | 57.362 | 50.554 | 52.876 | 53.738 | 52.607 | 53.143 | 54.215 | 52.190 | 54.271 |

BA en %, supports communs. CLOCK-LAG applique la fermeture connue à t−1 au flux **frais**, pas de réutilisation des valeurs anciennes. Les 991 événements reproduisent durée et horloge décalée exactement, contrairement à un simple repli par durée moyenne. Sur 731 jours récents ANY218 fermetures/195 déclenchements, MAX212/186, FIX4 182, CLOCK-LAG218/125 seuils satisfaits au point de fermeture imposé. ANY≠MAX132, ANY≠CLOCK-LAG453, CLOCK-LAG≠TOKEN-LAG378. 
- ANY52,607 vs CLOCK-LAG52,190, même nombre brut de prévisions correctes (delta brut 0.000 pp, ΔBA 0.417 pp, borne -1.575 pp). ANY−48 correctes nettes face à LAST57,362, borne−7,664 pp. MAX53,143 supérieur. TOKEN-LAG54,271 et FIX4 54,215 restent sous LAST.
- LENGTH2019 55,227 vs LAST51,005, +16 correctes nettes, borne+0,467 pp; récent52,876 vs57,362−32 nettes. Aucun transport. Le témoin CLOCK-LAG contrôle la suite des durées et non les positions des barres; comparer aussi TOKEN-LAG pour l'effet de contenu. Impossible d'assimiler meilleure structure à meilleur résultat. Cohortes réutilisées, TWIN non apparié, réserve fermée, aucune promotion.
