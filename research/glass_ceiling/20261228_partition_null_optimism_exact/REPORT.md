# Espérance exacte de l'optimisme conditionnel d'un dictionnaire

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/1d3167e4763ea0042aff290769c8aa3389a14f84/research/glass_ceiling/20261228_partition_null_optimism_exact/PROTOCOL.md). 284 fixtures, 4 096 permutations indépendantes énumérées sur petits parents, égalité exacte avec formule. 12 archives H1 TRAIN2018 vérifiées ; mêmes 8 726 observations, scores TRAIN reproduits (aucun DEV lu). Pas de nouveau fit ni re-tuning.

| Alphabet | Max BA TRAIN % | Espérance exacte sous nul % | Gain attendu vs LAST (pp) | Part du gain observé reproduite |
|---|---:|---:|---:|---:|
| LAST | 56,270 | 56,270 | 0,000 | — |
| WORD8 | 58,688 | 58,495 | 2,225 | 91,995 % |
| WORD8-AV | 63,977 | 63,961 | 7,691 | 99,792 % |
| WORD8-AVRP | 71,698 | 71,410 | 15,140 | 98,139 % |

L'espérance exacte pour AVRP de **71,410 %** est très proche de la médiane précédemment simulée 71,397 % (comparaison descriptive, moyenne≠médiane). Elle représente **98,139 % du gain observé contre LAST**, sans entraînement de milliers de modèles. Le gain sous nul de 15,140 points se décompose par nombre d'observations de chaque cellule :

| Taille cellule | Origines TRAIN | Gain nul (points BA) |
|---|---:|---:|
| 1 | 881 | 4,415 |
| 2–5 | 3732 | 7,025 |
| 6–10 | 2615 | 2,691 |
| >10 | 1498 | 1,010 |

Les cellules de taille ≤5 représentent 4 613 origines et **75,557 % du gain attendu sous nul**. Ce sont des contributions à l'optimisme empirique, pas une attribution de signal. 

## Identité

Dans un parent LAST où les N étiquettes comprennent K hausses, le nombre Z de hausses attribuées à une cellule de taille m a probabilité `C(K,z) C(N-K,m-z)/C(N,m)`. L'espérance exacte de son gain sur la décision du parent est
`( E[max((m-Z)N1,Z N0)] - (m/N) max((N-K)N1,K N0) ) / (2 N0 N1)`.
N0,N1 désignent les nombres totaux de cibles sur TRAIN. C'est non négatif puisque l'espérance d'un maximum est au moins le maximum des espérances. Somme exacte des fractions sur toutes cellules, dépendances ignorées pour l'espérance uniquement, pas pour variance/quantiles. Les petites fixtures énumèrent chaque attribution de K hausses sur N positions, et les deux cellules, y compris parents purs et m=0/N. Aucune donnée individuelle publiée.

**Utilité** : avant d'entraîner des tables toujours plus riches, on peut quantifier directement combien du gain TRAIN serait attendu d'une partition aléatoire conditionnellement à LAST. Une BA élevée n'est pas aussitôt une preuve d'information supplémentaire. Le nul conserve les compteurs par parent mais ne conserve pas la dynamique jointe des signes à travers le temps. Ni cette espérance ni son écart à la BA réelle ne sont une p-value de marché ou une borne théorique de généralisation. Pas de nouveau score TEST. Reproduction `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 60 python run.py <2018-H1-Q1Q2> <Q3> <Q4>`. CPU monothread <1 s observée. Réserve fermée.
