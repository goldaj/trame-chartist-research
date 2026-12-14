# VALID · Équilibrer 12 groupes de votes ne confirme aucun gain

Protocole préalable 054e66f3b0f677f0fce26f356ae31819ea725b06. TRAIN 2017–18, MONITOR 2019–21. 26 279 heures et 1 095 jours communs ; les décisions peuvent changer indépendamment à chaque origine, uniquement en présence d'un expert de sens opposé. Le clustering décrit des comportements de vote, pas l'identité des familles de modèles.

| Bras | H+1 | Réparées/nouvelles H+1 | J+1 | Réparées/nouvelles J+1 |
|---|---:|---:|---:|---:|
| CUT/TWIN | 55,964 % | — | 55,062 % | — |
| Poids égal par expert | 55,965 % | 17/16 | 55,062 % | 0/0 |
| Poids égal par groupe | 55,935 % | 12/19 | 55,062 % | 0/0 |
| Groupes de mêmes tailles, membres permutés | 55,960 % | 0/1 | 55,062 % | 0/0 |
| Pondération apprise des fractions par groupe | 56,001 % | 40/29 | 54,615 % | 44/45 |

Un seul groupe absorbe 223/235 experts H+1 et 188/209 J+1 : la distance Hamming moyenne écrase les raretés dans une très grosse classe. Le meilleur bras horaire gagne 0,037 point (quantiles 5–95 % appariés [−0,019 ; +0,098]) ; cette calibration quotidienne perd en précision équilibrée malgré presque autant de corrections que d'erreurs. Une suite pertinente pourrait équilibrer la distance elle-même sur les occurrences rares, plutôt que juste les groupes obtenus. Aucun seuil confirmé et réserve fermée.
