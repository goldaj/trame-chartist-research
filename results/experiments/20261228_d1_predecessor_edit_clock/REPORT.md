# Grammaire dynamique : deuxième désaccord avec le token précédent

Protocole `028cbe06e7e477bfd0c9a9d924a3de7f328a051c` gelé avant données. 26 244 fixtures (6 561 mots ×4 parseurs), 209 952 vérifications de préfixe et correspondance des durées exactes pour 906 événements CLOCK-LAG. Pas de recomposition du passé. Les chiffres ci-dessous sont BA %, mêmes cibles dans chaque fenêtre.

| DEV | LAST | AGE | LENGTH | EMIT | REPEAT | REVERSE | FIX4 | CLOCK-LAG | TOKEN-LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44.059 | 46.385 | 43.988 | 50.156 | 44.489 | 51.139 | 51.286 | 47.384 | 45.904 |
| 2016 | 53.068 | 46.190 | 54.753 | 52.500 | 52.308 | 45.046 | 52.610 | 52.390 | 49.945 |
| 2017 | 46.597 | 49.608 | 44.725 | 48.734 | 45.907 | 49.964 | 47.246 | 47.395 | 49.809 |
| 2018 | 55.632 | 50.008 | 50.814 | 51.036 | 51.257 | 53.302 | 52.137 | 46.261 | 48.970 |
| 2019 | 51.005 | 49.097 | 49.739 | 53.977 | 53.582 | 52.484 | 53.133 | 55.193 | 52.285 |
| 2020–21 | 57.362 | 52.870 | 52.753 | 51.963 | 55.281 | 53.893 | 52.309 | 49.925 | 51.356 |

Sur 731 jours 2020/21 : REPEAT 178 fermetures dont 170 au deuxième désaccord, REVERSE 192/186, FIX4 182, CLOCK-LAG 179/134. Le comptage par fenêtre peut différer d'une fermeture aux frontières puisque le témoin est retardé exactement d'une barre. REPEAT et CLOCK-LAG diffèrent sur 409 états; CLOCK-LAG et TOKEN-LAG sur 330. REPEAT 55,281 % versus CLOCK-LAG 49,925 % (44 bonnes prévisions nettes supplémentaires, borne descriptive +2,301 pp) et TOKEN-LAG 51,356 % (+33 nettes, borne +1,791 pp). Comparaison FIX4 +2,972 pp, borne −1,083 pp. **LAST reste supérieur 57,362 %, 7 prévisions nettes de moins (182 réparations/189 dégradations), borne −6,807 pp.** L'écart au témoin à durée identique suggère que le placement/contenu non retardé apporte quelque chose sur ce lot, mais pas de gain prédictif par rapport à la référence locale ni preuve indépendante. Ce contrôle retarde également le mot précédent, donc ne sépare pas parfaitement placement et contenu du nouveau mot. Les anciennes fenêtres n'établissent pas de transport. Les champs historiques `vsMAX` et `any_vs_max` du format de métriques désignent ici REVERSE et REPEAT vs REVERSE, pas la grammaire de mouvement dominant. Aucun nouveau seuil ni promotion. 54 évaluations, CSV Bitstamp préexistant 2012–21, sans réserve, pas de prix/poids/prédictions individuelles publiés.

Reproduction : `node run.js prefix.csv` avec strictement les lignes 1–3654 du CSV épinglé, empreinte FNV vérifiée dans code.